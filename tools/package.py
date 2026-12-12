"""Build the Windows Steam distribution from the release sources."""

import argparse
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MOD_ID = "BuckshotRouletteMod-ItemPlacement"
DOCS = ("README.md", "README.ja.md", "LICENSE.txt", "NOTICE.txt")
INSTALLER = (
    "Install-ItemPlacement.cmd",
    "Check-ItemPlacement-Hooks.cmd",
    "install_item_placement.py",
    "inspect_pck.py",
    "repair_item_placement_hooks.py",
)


def write_zip(destination, files, mode):
    with ZipFile(destination, mode) as archive:
        for name, data in files.items():
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(destination) as archive:
        if archive.namelist() != list(files) or archive.testzip() is not None:
            raise ValueError("The generated ZIP failed verification")


def package(output):
    source = ROOT / "mods" / MOD_ID
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    if f"{manifest['namespace']}-{manifest['name']}" != MOD_ID:
        raise ValueError("The manifest ID does not match the mod directory")

    version = manifest["version_number"]
    if version == "1.0.0":
        version = "1.0"
    inner_files = {
        f"mods-unpacked/{MOD_ID}/{name}": (source / name).read_bytes()
        for name in ("manifest.json", "mod_main.gd", "slot_selector.gd")
    }
    mod_zip = BytesIO()
    write_zip(mod_zip, inner_files, "w")

    files = {name: (ROOT / name).read_bytes() for name in DOCS}
    files.update({name: (ROOT / "tools" / name).read_bytes() for name in INSTALLER})
    files[f"{MOD_ID}.zip"] = mod_zip.getvalue()
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"BuckshotRoulette-Item-Placement-Suggestions-v{version}.zip"
    write_zip(archive, files, "x")
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "out")
    print(package(parser.parse_args().out))
