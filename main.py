#!/usr/bin/env python3
"""Deterministic entrypoint for Hamster vs. Croissant: The Wordless Rescue."""

from __future__ import annotations

import hashlib
import os
import struct
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_BYTES = 1_048_576
EXPECTED_DIM = 1024
ASSET_NAME = "hamster_croissant.jpg"
EXPECTED_SHA256 = "8b62a4971a02df06810e778b140c6331ebe3bf5b8e180ad56bc9de0d82b32bd7"
DEFAULT_OUTPUT = Path("/output/entry.png")


def read_jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width and height from a JPEG byte stream."""
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise ValueError("Invalid JPEG header or EOI marker")
    idx = 2
    length = len(data)
    while idx + 4 <= length:
        if data[idx] != 0xFF:
            raise ValueError(f"Malformed JPEG marker at offset {idx}")
        while idx < length and data[idx] == 0xFF:
            idx += 1
        if idx >= length:
            break
        marker = data[idx]
        idx += 1
        if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
            continue
        if idx + 2 > length:
            break
        seg_len = struct.unpack(">H", data[idx : idx + 2])[0]
        if seg_len < 2 or idx + seg_len > length:
            raise ValueError("Truncated JPEG segment")
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[idx + 3 : idx + 7])
            return width, height
        idx += seg_len
    raise ValueError("JPEG SOF marker not found")


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width and height from a PNG byte stream."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) < 33:
        raise ValueError("Invalid PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("Missing PNG IHDR chunk")
    if b"IEND" not in data[-16:]:
        raise ValueError("Missing PNG IEND chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate_image(data: bytes) -> tuple[str, int, int]:
    """Validate format, dimensions, digest, and byte budget against competition gate."""
    if len(data) == 0 or len(data) > MAX_BYTES:
        raise ValueError(f"Image size {len(data)} exceeds limit {MAX_BYTES}")
    actual_sha = hashlib.sha256(data).hexdigest()
    if actual_sha != EXPECTED_SHA256:
        raise ValueError(f"SHA-256 mismatch: {actual_sha} != {EXPECTED_SHA256}")
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        fmt = "PNG"
        width, height = read_png_dimensions(data)
    elif data.startswith(b"\xff\xd8"):
        fmt = "JPEG"
        width, height = read_jpeg_dimensions(data)
    else:
        raise ValueError("Unsupported image format; expected PNG or JPEG")
    if width != EXPECTED_DIM or height != EXPECTED_DIM:
        raise ValueError(f"Dimensions {width}x{height} do not match {EXPECTED_DIM}x{EXPECTED_DIM}")
    return fmt, width, height


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Load the bundled entry image, validate it, and write it atomically to output_path."""
    asset_path = Path(__file__).resolve().parent / ASSET_NAME
    data = asset_path.read_bytes()
    validate_image(data)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(f".{output_path.name}.tmp.{os.getpid()}")
    tmp_path.write_bytes(data)
    os.replace(tmp_path, output_path)
    return output_path


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    write_entry(target)


if __name__ == "__main__":
    main()
