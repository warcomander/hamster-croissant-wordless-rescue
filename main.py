#!/usr/bin/env python3
"""Crank by Crank, the Rescue Moves.

Wordless picture entry: a tiny grey-and-white hamster in a red scarf,
teeth clenched and sweating, works a wooden hand winch whose rope is
looped around a giant croissant, hauling it across a warm kitchen
counter crank by crank. The program copies the bundled artwork
byte-for-byte to /output/entry.png (a whole JPEG, 1024x1024, under
1 MiB), deterministically and with no network access.
"""

from pathlib import Path
import shutil


MAX_BYTES = 1024 * 1024  # entry gate: image must be at most 1 MiB


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    data = source.read_bytes()
    if not data:
        raise ValueError("entry.jpg is empty")
    # Whole-JPEG check: SOI marker first, EOI marker last.
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.jpg exceeds the 1 MiB gate")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
