"""Install Item Placement for Buckshot Roulette Steam Windows build 16736575."""

import argparse
import hashlib
import json
import mmap
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

import inspect_pck as pck
import repair_item_placement_hooks as hooks


MOD = "BuckshotRouletteMod-ItemPlacement"
SOURCE_DIR = "ItemPlacement-Source"
MOD_FILES = ("manifest.json", "mod_main.gd", "slot_selector.gd")
GAME = Path(pck.EXE).parent.as_posix()
MOD_ZIP = f"{GAME}/mods/{MOD}.zip"
OLD_ZIP = f"{GAME}/mods/PCGameMod-ItemPlacement.zip"
RECEIPT = ".buckshot-item-placement.json"
TRANSACTION = ".buckshot-item-placement-transaction"
EXE_SHA = "df2f8a31bd469438a1a29f831945ccea7b26963ab735f73b32936792207b1663"
LOADER_SHA = "baf1613fe6691fdf7e5b6ccbd36dd23614a7cb2eeab7ffecc2823515c60e1482"
CLASS_CACHE = ".godot/global_script_class_cache.cfg"
LOADER_CACHE = "addons/mod_loader/setup/global_script_class_cache_mod_loader.cfg"
OVERRIDE = f"{GAME}/override.cfg"
OVERRIDE_DATA = b"""[application]
config/use_hidden_project_data_directory=false

[autoload]
ModLoaderStore="*res://addons/mod_loader/mod_loader_store.gd"
ModLoader="*res://addons/mod_loader/mod_loader.gd"

[debug]
gdscript/warnings/inference_on_variant=1
"""


def target(root, name):
    parts = name.split("/")
    if any(part in ("", ".", "..") or ":" in part or "\\" in part for part in parts):
        raise ValueError(f"Invalid path: {name}")
    path = root.joinpath(*parts)
    if path.resolve() != path:
        raise ValueError(f"Redirected path: {path}")
    return path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require_hash(path, expected):
    if pck.digest_file(path) != expected:
        raise ValueError(f"SHA-256 mismatch: {path}")


def stage_mod(stage, mod):
    destination = target(stage, MOD_ZIP)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if mod is not None:
        shutil.copyfile(mod, destination)
    else:
        # Keep the distribution sources outside the loader's search paths.
        bundle = Path(__file__).resolve().parent
        with zipfile.ZipFile(destination, "x") as archive:
            for name in MOD_FILES:
                data = target(bundle, f"{SOURCE_DIR}/{name}").read_bytes()
                if not data.strip():
                    raise ValueError(f"Empty mod source: {name}")
                entry = zipfile.ZipInfo(f"mods-unpacked/{MOD}/{name}")
                archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    validate_archive(destination)
    return destination


def validate_archive(path):
    prefix = f"mods-unpacked/{MOD}/"
    names = {prefix + name for name in MOD_FILES}
    with zipfile.ZipFile(path) as archive:
        if set(archive.namelist()) != names or len(archive.namelist()) != len(names) or archive.testzip():
            raise ValueError("Invalid Item Placement archive")
        info = json.loads(archive.read(prefix + "manifest.json"))
        if f"{info['namespace']}-{info['name']}" != MOD:
            raise ValueError("Unexpected Mod ID")


def cache_entries(raw):
    match = re.fullmatch(r"list=Array\[Dictionary\]\(\[(.*)\]\)",
                         raw.decode("utf-8-sig").replace("\r", "").strip(), re.S)
    if not match:
        raise ValueError("Unexpected global class cache")
    return match[1].strip()


def stage_loader(root, stage, loader):
    require_hash(loader, LOADER_SHA)
    files = {}

    def write(name, data):
        path = target(stage, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        files[name] = digest(data)

    with zipfile.ZipFile(loader) as archive:
        loader_cache = cache_entries(archive.read(LOADER_CACHE))
        for entry in archive.infolist():
            if entry.is_dir():
                continue
            if not entry.filename.startswith("addons/"):
                raise ValueError(f"Unexpected loader file: {entry.filename}")
            data = archive.read(entry)
            if entry.filename == hooks.GENERATOR:
                data = hooks.replace_once(data, hooks.OLD_GENERATOR, hooks.NEW_GENERATOR)
            write(entry.filename, data)
    with target(root, pck.EXE).open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
        _, _, entries = pck.read_entries(data)
        paths = [name for name in entries if name.startswith(".godot/")]
        if CLASS_CACHE not in paths:
            raise ValueError("Game class cache is missing")
        for index, name in enumerate(paths, 1):
            payload = pck.read_entry(data, entries[name])
            if name == CLASS_CACHE:
                joined = loader_cache + ", " + cache_entries(payload)
                classes = re.findall(r'"class"\s*:\s*&"([^"]+)"', joined)
                if not classes or len(classes) != len(set(classes)):
                    raise ValueError("Conflicting or missing global classes")
                payload = ("list=Array[Dictionary]([" + joined + "])\n").encode()
            write(name[1:], payload)
            if index % 200 == 0 or index == len(paths):
                print(f"Prepared Godot files: {index}/{len(paths)}", flush=True)
    write(OVERRIDE, OVERRIDE_DATA)
    return files


def check_hook_pack(root, exclusive=False):
    pack = target(root, hooks.HOOKS)
    if not pack.is_file():
        raise ValueError("mod-hooks.zip has not been generated. Start the game from Steam, "
                         "then close it when prompted to restart. If you already did this, check modloader.log.")
    with zipfile.ZipFile(pack) as archive:
        names = archive.namelist()
        required = {hooks.ITEM_SCRIPT, "scripts/ButtonClass_Main.gd"}
        if (not required.issubset(names) or len(names) != len(set(names)) or archive.testzip()
                or exclusive and set(names) != required):
            raise ValueError("Unexpected generated hook pack contents")
        if hooks.NEW_CALL not in archive.read(hooks.ITEM_SCRIPT):
            raise ValueError("SetIntakeFocus hook does not forward state")
        if not re.search(rb"call_hooks\(vanilla_\d+_OnPress, \[\], \d+\)", archive.read("scripts/ButtonClass_Main.gd")):
            raise ValueError("OnPress hook was not generated")


def load_receipt(root):
    record = json.loads(target(root, RECEIPT).read_text(encoding="utf-8"))
    files = record["files"]
    if record["build"] != pck.BUILD or not {MOD_ZIP, OVERRIDE}.intersection(files):
        raise ValueError("Unexpected install receipt")
    for name, sha in files.items():
        if name not in (MOD_ZIP, OVERRIDE) and not name.startswith(("addons/", "godot/")):
            raise ValueError(f"Unexpected owned path: {name}")
        require_hash(target(root, name), sha)
    return record


def check_game_stopped():
    if os.name == "nt":
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
             "if (Get-Process -Name 'Buckshot Roulette' -ErrorAction SilentlyContinue) { exit 3 }; exit 0"],
            creationflags=subprocess.CREATE_NO_WINDOW, check=False, timeout=10,
        )
        if result.returncode != 0:
            raise ValueError("Close Buckshot Roulette before modifying its files")


def apply(root, action, loader, mod):
    require_hash(target(root, pck.EXE), EXE_SHA)
    if action in ("verify", "verify-hooks"):
        load_receipt(root)
        if action == "verify-hooks":
            check_hook_pack(root)
        return
    check_game_stopped()
    work = target(root, TRANSACTION)
    work.mkdir()
    stage, backup = work / "new", work / "old"
    stage.mkdir()
    changed = []
    finished = False
    try:
        owned = target(root, RECEIPT)
        before = None if action in ("install", "attach") else load_receipt(root)
        if action in ("install", "attach", "update"):
            mod_stage = stage_mod(stage, mod)
            if target(root, OLD_ZIP).exists():
                raise ValueError("Legacy Item Placement ZIP is still installed")
        if action in ("install", "attach"):
            if owned.exists() or target(root, MOD_ZIP).exists():
                raise ValueError("Item Placement is already present. Use update for an installation with a receipt.")
            if action == "install" and any(target(root, name).exists() for name in ("addons", "godot", OVERRIDE, hooks.HOOKS)):
                raise ValueError("Existing loader files found. Use attach for a matching corrected loader.")
            files = stage_loader(root, stage, loader)
            if action == "attach":
                for name, sha in files.items():
                    require_hash(target(root, name), sha)
                if target(root, hooks.HOOKS).exists():
                    with zipfile.ZipFile(target(root, hooks.HOOKS)) as existing:
                        if set(existing.namelist()) & {hooks.ITEM_SCRIPT, "scripts/ButtonClass_Main.gd"}:
                            check_hook_pack(root)
                files = {}
        else:
            files = dict(before["files"])

        def move_out(name):
            original = target(root, name)
            saved = target(backup, name)
            saved.parent.mkdir(parents=True, exist_ok=True)
            os.replace(original, saved)
            changed.append((original, saved))

        def publish(name):
            destination = target(root, name)
            if destination.exists():
                raise ValueError(f"Destination already exists: {destination}")
            destination.parent.mkdir(parents=True, exist_ok=True)
            os.rename(target(stage, name), destination)
            changed.append((destination, None))

        if action in ("remove", "uninstall"):
            if action == "uninstall":
                if OVERRIDE not in files:
                    raise ValueError("This receipt does not own a loader. Run remove.")
                other_zips = [path.name for path in target(root, MOD_ZIP).parent.glob("*")
                              if path.is_file() and path.suffix.lower() == ".zip" and path.name != Path(MOD_ZIP).name]
                unpacked = any(target(root, path).is_dir() and any(target(root, path).iterdir())
                               for path in ("mods-unpacked", f"{GAME}/mods-unpacked"))
                if other_zips or unpacked:
                    raise ValueError("Other Mod files are present. Run remove to retain their loader.")
                if target(root, hooks.HOOKS).exists():
                    check_hook_pack(root, exclusive=True)
                    move_out(hooks.HOOKS)
                for name in sorted(files, key=lambda name: name != OVERRIDE):
                    move_out(name)
            elif MOD_ZIP in files:
                move_out(MOD_ZIP)
                del files[MOD_ZIP]
            move_out(RECEIPT)
            if action == "remove" and files:
                before["files"] = files
                target(stage, RECEIPT).write_text(json.dumps(before, indent=2) + "\n", encoding="utf-8")
                publish(RECEIPT)
        else:
            files[MOD_ZIP] = pck.digest_file(mod_stage)
            if action == "update":
                if MOD_ZIP in before["files"]:
                    move_out(MOD_ZIP)
                move_out(RECEIPT)
                publish(MOD_ZIP)
            elif action == "attach":
                publish(MOD_ZIP)
            else:
                for name in sorted(files, key=lambda name: name == OVERRIDE):
                    publish(name)
            for name, sha in files.items():
                require_hash(target(root, name), sha)
            target(stage, RECEIPT).write_text(json.dumps({"build": pck.BUILD, "files": files}, indent=2) + "\n",
                                              encoding="utf-8")
            publish(RECEIPT)
        finished = True
    except BaseException:
        for path, saved in reversed(changed):
            if saved is None:
                path.unlink()
            else:
                os.replace(saved, path)
        finished = True
        raise
    finally:
        if finished:
            shutil.rmtree(work)


def pick_game_root():
    launcher_dir = Path(__file__).resolve().parent
    if (launcher_dir / pck.EXE).is_file():
        print(f"Steam game folder: {launcher_dir}", flush=True)
        return launcher_dir
    default = (Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
               / "Steam/steamapps/common/Buckshot Roulette")
    if (default / pck.EXE).is_file():
        print(default)
        prompt = "Enter: use this folder, or paste the Steam game folder: "
    else:
        prompt = "Paste the Steam game folder: "
    value = input(prompt).strip().strip('"')
    if value:
        return Path(value)
    if (default / pck.EXE).is_file():
        return default
    raise ValueError("No Steam game folder selected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "attach", "update", "verify", "verify-hooks", "remove", "uninstall"))
    parser.add_argument("--game-root", type=Path)
    parser.add_argument("--launcher", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--loader", type=Path)
    parser.add_argument("--mod", type=Path, help="Use an explicit mod ZIP instead of the bundled sources")
    args = parser.parse_args()
    if not args.launcher and args.game_root is None:
        parser.error("--game-root is required")
    if args.launcher and args.action == "install" and args.loader is None:
        args.loader = Path(__file__).with_name("ModLoader-Self-Setup_7.0.1-WIN.zip")
        if not args.loader.is_file():
            parser.exit(1, f"Place {args.loader.name} next to Install-ItemPlacement.cmd.\n")
    if args.action in ("install", "attach") and args.loader is None:
        parser.error("--loader is required for install and attach")
    try:
        root = args.game_root if args.game_root is not None else pick_game_root()
        apply(root.resolve(strict=True), args.action, args.loader, args.mod)
    except (OSError, ValueError, KeyError, EOFError, zipfile.BadZipFile, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"Item Placement: {error}\n")
    print(f"Item Placement: {args.action} OK", flush=True)


if __name__ == "__main__":
    main()
