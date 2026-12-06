"""The Monday Globe: one newspaper front page for Monday 7 December 2026.

This entrypoint uses only the standard library. The front page was
rendered in advance with src/render.py and ships as entry.png; the
program checks the PNG header, dimensions and size before copying it
to the output directory.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_size(data: bytes) -> tuple[int, int]:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("shipped asset is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    asset = here / "entry.png"
    data = asset.read_bytes()
    width, height = png_size(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"image too large: {width}x{height}")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image too heavy: {len(data)} bytes")

    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents: the output directory may be a mount point.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.png").write_bytes(data)
    print(f"wrote {out / 'entry.png'} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
