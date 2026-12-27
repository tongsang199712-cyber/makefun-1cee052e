#!/usr/bin/env python3
"""Write the entry image: a penguin working the lighthouse night shift.

The picture ships beside this script as entry.png. Running the script
validates the PNG (signature, IHDR dimensions, expected 1024x1024 size)
and copies it into the output folder the grader reads: /output when that
directory exists, otherwise ./output next to this file.
"""

import struct
from pathlib import Path

PNG_HEADER = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
ENTRY_NAME = "entry.png"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height from the IHDR chunk after the PNG header."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def load_entry(here: Path) -> bytes:
    """Load and validate the bundled entry image."""
    source = here / ENTRY_NAME
    data = source.read_bytes()
    if not data.startswith(PNG_HEADER):
        raise ValueError(f"{source} is not a PNG file")
    width, height = png_dimensions(data)
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(
            f"expected a {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]} entry, "
            f"got {width}x{height}"
        )
    return data


def output_directory(here: Path) -> Path:
    """Pick the grader's /output when present, else a local output folder."""
    system_output = Path("/output")
    return system_output if system_output.is_dir() else here / "output"


def main() -> None:
    here = Path(__file__).resolve().parent
    data = load_entry(here)
    destination_dir = output_directory(here)
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / ENTRY_NAME
    destination.write_bytes(data)
    width, height = png_dimensions(data)
    print(f"Wrote {destination} ({len(data)} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
