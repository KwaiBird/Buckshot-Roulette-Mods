"""Build the ready-to-load ZIP from a source checkout with Python 3.10+."""

import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo, is_zipfile

ROOT = Path(__file__).resolve().parents[1]
MOD_ID = "BuckshotRouletteMod-ItemPlacement"
DOCS = ("README.md", "README.ja.md", "LICENSE.txt", "NOTICE.txt")


def package(output):
    source = ROOT / "mods" / MOD_ID
    files = {name: source / name for name in ("manifest.json", "mod_main.gd", "slot_selector.gd")}
    files.update({name: ROOT / name for name in DOCS})
    entries = {}
    for name, path in files.items():
        data = path.read_bytes().replace(b"\r\n", b"\n")
        if (not data.decode("utf-8").strip() or b"\0" in data
                or data.startswith((b"Rar!\x1a\x07", b"7z\xbc\xaf\x27\x1c", b"MZ"))
                or is_zipfile(BytesIO(data))):
            raise ValueError(f"Empty file, binary or nested archive: {name}")
        entries[f"mods-unpacked/{MOD_ID}/{name}"] = data

    manifest = json.loads(entries[f"mods-unpacked/{MOD_ID}/manifest.json"])
    if f"{manifest['namespace']}-{manifest['name']}" != MOD_ID:
        raise ValueError("The manifest ID does not match the mod directory")
    version = manifest["version_number"]
    for name, label in (("README.md", "Version"), ("README.ja.md", "バージョン")):
        if f"{label} {version}" not in entries[f"mods-unpacked/{MOD_ID}/{name}"].decode().splitlines():
            raise ValueError(f"Version mismatch in {name}")

    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{MOD_ID}-{version}.zip"
    with ZipFile(archive, "x") as zipped:
        for name, data in entries.items():
            entry = ZipInfo(name)
            entry.create_system = 0
            zipped.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as zipped:
        if zipped.namelist() != list(entries) or zipped.testzip() is not None:
            raise ValueError("Unexpected ZIP contents or checksum failure")
        if any(zipped.read(name) != data for name, data in entries.items()):
            raise ValueError("ZIP content differs from source")
    print(f"{archive}\nSHA-256 {hashlib.sha256(archive.read_bytes()).hexdigest()}")
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "out")
    package(parser.parse_args().out)
