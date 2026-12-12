"""Read the Godot PCK entries required by the installer."""

import hashlib
import struct

BUILD = "16736575"
EXE = "Buckshot Roulette_windows/Buckshot Roulette.exe"


def digest_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_entries(data):
    footer = len(data) - 12
    length, magic = struct.unpack_from("<Q4s", data, footer)
    start = footer - length
    if magic != b"GDPC" or not 0 <= start <= footer - 100:
        raise ValueError("Invalid embedded PCK footer")
    magic, version, major, minor, patch, flags, base = struct.unpack_from("<4s5IQ", data, start)
    if (magic, version, major, minor, patch, flags) != (b"GDPC", 2, 4, 1, 1, 0):
        raise ValueError("Expected the unencrypted Godot 4.1.1 PCK v2 layout")
    count, = struct.unpack_from("<I", data, start + 96)
    cursor = start + 100
    entries = {}
    for _ in range(count):
        path_length, = struct.unpack_from("<I", data, cursor)
        cursor += 4
        if path_length == 0 or cursor + path_length + 36 > base:
            raise ValueError("Invalid PCK directory bounds")
        uri = data[cursor:cursor + path_length].rstrip(b"\0").decode("utf-8")
        cursor += path_length
        offset, size, md5, entry_flags = struct.unpack_from("<QQ16sI", data, cursor)
        cursor += 36
        path = uri.removeprefix("res://")
        if (path == uri or any(part in ("", ".", "..") for part in path.split("/"))
                or ":" in path or "\\" in path or path in entries
                or entry_flags or not base <= base + offset <= base + offset + size <= footer):
            raise ValueError(f"Invalid or unsupported PCK entry: {uri}")
        entries[path] = {"offset": base + offset, "size": size, "md5": md5.hex()}
    print(f"PCK directory read: {count} entries", flush=True)
    return start, base, entries


def read_entry(data, entry):
    offset = entry["offset"]
    payload = data[offset:offset + entry["size"]]
    if hashlib.md5(payload).hexdigest() != entry["md5"]:
        raise ValueError(f"Embedded checksum mismatch at {offset}")
    return payload
