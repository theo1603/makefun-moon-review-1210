#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon
reviewing Earth to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable (e.g. local runs).

The line leans on what only the Moon can say: it has shown Earth one
face for four billion years (tidal locking), it pulls the tides, and
lately Earth's cities glow back at it. The review verdict withholds
the fifth star on the far side it also withholds.
"""

import os

LINE = (
    "I've shown you one face for four billion years, pulled your tides, "
    "watched your cities glow back: four stars; the fifth is on my far side."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"

    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            break
        except OSError:
            continue
    else:
        raise OSError("could not write entry.txt to /output or ./output")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
