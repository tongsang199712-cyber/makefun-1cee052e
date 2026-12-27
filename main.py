#!/usr/bin/env python3
"""Write the bundled entry image (a penguin on lighthouse night shift) to the output folder."""

import struct
from pathlib import Path

PNG_HEADER = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the IHDR chunk that follows the PNG header."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    return struct.unpack(">II", data[16:24])


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_HEADER):
        raise ValueError(f"{source} is not a PNG file")
    width, height = png_dimensions(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected a 1024x1024 entry, got {width}x{height}")

    output_dir = Path("/output") if Path("/output").is_dir() else here / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    destination.write_bytes(data)
    print(f"Wrote {destination} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
