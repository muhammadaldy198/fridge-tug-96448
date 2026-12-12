#!/usr/bin/env python3
"""Write the redo16 one-line joke to /output/entry.txt."""
from pathlib import Path

LINE = "My fridge door seals so tight it suctioned to my hand, so my midnight cheese now takes a tug-of-war with the crisper drawer."


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
