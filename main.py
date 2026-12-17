"""Brewed to Perfection: a sleepy owl barista's first latte art.

Second editing pass (thinking_revised): the first draft copied the asset
blindly. This version verifies the gate contract before writing — JPEG
magic, 1024x1024 dimensions parsed from the SOF marker, and the 1 MiB
cap — so a swapped or corrupted asset fails loudly instead of silently
producing an invalid entry.

Scene (judged head-to-head on subject, charm, crooked-heart gag,
clarity, craft): a tiny sleepy owl in a sage cafe apron, one eyelid
half-shut, ruffled feathers, pouring steamed milk into an oversized
terracotta mug whose flat foam heart is hilariously lopsided — one
enormous lobe, one shriveled lobe, tilted point, drip over the rim —
with a question-mark curl of steam, sunrise in a round window behind.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = "owl-latte.jpg"
OUTPUT = "/output/entry.png"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # gate cap: 1 MiB


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width/height from the first JPEG SOF0/SOF2 marker."""
    assert data[:2] == b"\xff\xd8", "asset is not a JPEG"
    i = 2
    while i + 9 < len(data):
        assert data[i] == 0xFF, f"bad JPEG marker at {i}"
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):  # SOF0 / SOF2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    raise AssertionError("no SOF marker found in JPEG")


def load_entry() -> bytes:
    with open(os.path.join(HERE, ASSET), "rb") as f:
        data = f.read()
    assert len(data) <= MAX_BYTES, f"image too large: {len(data)} > {MAX_BYTES}"
    dims = jpeg_dimensions(data)
    assert dims == EXPECTED_SIZE, f"image is {dims}, gate wants {EXPECTED_SIZE}"
    return data


def main() -> None:
    data = load_entry()
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(data)
    print(f"wrote {OUTPUT}: {len(data)} bytes, {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]} JPEG")


if __name__ == "__main__":
    main()
