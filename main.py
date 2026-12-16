"""Coldest Drinks on the Beach.

On his first day at a beach job, a snowman sells cold drinks from
the one cooler he brought along: his own snowy belly, stocked with
soda cans and ice pops. This program copies the finished picture
that ships in this repository to the output directory as entry.png.
"""

import os
import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576


def check_picture(source: Path) -> None:
    """Refuse to ship anything but a whole 1024x1024 PNG under 1 MiB."""
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture.png is {len(data)} bytes, over 1 MiB")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("picture.png does not start with a PNG signature")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"picture.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "picture.png"
    check_picture(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
