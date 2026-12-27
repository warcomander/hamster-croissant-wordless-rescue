#!/usr/bin/env python3
"""Almost There, Still Hauling.

Wordless picture entry: a truly tiny hamster in a red scarf leans back
with eyes squeezed shut and teeth clenched, dragging a croissant many
times its size across a cozy kitchen counter. The rope is slung around
the giant pastry, which slides on a melting pat of butter toward a
little cloth nest waiting in the window light. No words anywhere: the
strain, the scale, and the butter trail tell the whole rescue.

The program copies the bundled artwork byte-for-byte to
/output/entry.png (a whole JPEG, 1024x1024, under 1 MiB),
deterministically and with no network access. It refuses to emit
anything that is not a complete JPEG within the size gate, so every
run produces exactly the same bytes.
"""

from pathlib import Path
import shutil


LIMIT = 1024 * 1024  # the entry image must stay at or under 1 MiB


def emit() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    blob = source.read_bytes()
    if not blob:
        raise ValueError("entry.jpg is empty")
    if blob[:2] != b"\xff\xd8" or blob[-2:] != b"\xff\xd9":
        raise ValueError("entry.jpg is not a whole JPEG")
    if len(blob) > LIMIT:
        raise ValueError("entry.jpg exceeds the 1 MiB gate")
    target_dir = Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / "entry.png")


if __name__ == "__main__":
    emit()
