#!/usr/bin/env python3
"""Front-page image for Friday 4 December 2026.

The repository holds the finished image (entry.png), drawn for this
competition: a front page summing up the day's world news. This program
simply copies it to the output path, so both graded runs write the
same bytes. Standard library only; no network.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def check_png(path: Path) -> None:
    """Refuse (loudly, on stderr) an image past the gate's limits.

    The gate itself still decides; this just surfaces a problem locally
    before submission. Limits: whole PNG, at most 1 MiB, at most 1024x1024.
    """
    import struct
    import sys

    data = path.read_bytes()
    if len(data) > 1_048_576:
        print(f"picture cap: entry.png is {len(data)} bytes (max 1048576)", file=sys.stderr)
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        print("picture: entry.png is not a PNG", file=sys.stderr)
        return
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        print(f"picture cap: entry.png is {width}x{height} (max 1024x1024)", file=sys.stderr)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    check_png(SOURCE)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
