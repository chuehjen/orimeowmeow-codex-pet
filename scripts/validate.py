#!/usr/bin/env python3
from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "spritesheet.webp": (1536, 1872),
    "preview.webp": None,
}


def webp_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError(f"{path.name} is not a WebP file")

    offset = 12
    while offset + 8 <= len(data):
        chunk = data[offset : offset + 4]
        size = struct.unpack_from("<I", data, offset + 4)[0]
        start = offset + 8

        if chunk == b"VP8X" and start + 10 <= len(data):
            width = 1 + int.from_bytes(data[start + 4 : start + 7], "little")
            height = 1 + int.from_bytes(data[start + 7 : start + 10], "little")
            return width, height

        if chunk == b"VP8 " and start + 10 <= len(data):
            width = struct.unpack_from("<H", data, start + 6)[0] & 0x3FFF
            height = struct.unpack_from("<H", data, start + 8)[0] & 0x3FFF
            return width, height

        if chunk == b"VP8L" and start + 5 <= len(data):
            b0, b1, b2, b3 = data[start + 1 : start + 5]
            width = 1 + (((b1 & 0x3F) << 8) | b0)
            height = 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
            return width, height

        offset = start + size + (size % 2)

    raise ValueError(f"could not read WebP dimensions for {path.name}")


def main() -> None:
    manifest_path = ROOT / "pet.json"
    manifest = json.loads(manifest_path.read_text())
    required = ["id", "displayName", "description", "spritesheetPath", "kind"]
    missing = [key for key in required if key not in manifest]
    if missing:
        raise SystemExit(f"pet.json missing keys: {', '.join(missing)}")

    if manifest["id"] != "orimeowmeow":
        raise SystemExit("pet.json id must be orimeowmeow")

    for name, expected_size in EXPECTED.items():
        path = ROOT / name
        if not path.exists():
            raise SystemExit(f"missing {name}")
        size = webp_size(path)
        if expected_size and size != expected_size:
            raise SystemExit(f"{name} has size {size}, expected {expected_size}")
        print(f"{name}: WebP {size[0]}x{size[1]}")

    print("pet.json: ok")
    print("OriMeowMeow package: ok")


if __name__ == "__main__":
    main()

