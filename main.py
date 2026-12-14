"""Write the loaf image to the output path the grader expects.

The scene: a tiny flour dusted kitchen robot proudly hoists a lopsided
sourdough loaf that droops off the edge of its board.
"""

import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)


def main() -> None:
    source = Path(__file__).resolve().parent / "loaf_achieved.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("loaf_achieved.png is not a PNG image")
    if len(data) > MAX_BYTES:
        raise ValueError("loaf_achieved.png exceeds the size limit")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"loaf_achieved.png is {width}x{height}, want 1024x1024")
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


if __name__ == "__main__":
    main()
