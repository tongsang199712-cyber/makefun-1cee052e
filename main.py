#!/usr/bin/env python3
"""Write the bundled entry image (a penguin on lighthouse night shift) to the output folder."""

from pathlib import Path

PNG_HEADER = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_HEADER):
        raise ValueError(f"{source} is not a PNG file")

    output_dir = Path("/output") if Path("/output").is_dir() else here / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    destination.write_bytes(data)
    print(f"Wrote {destination} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
