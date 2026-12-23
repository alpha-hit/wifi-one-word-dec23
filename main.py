#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now.

One unforgettable English word for the current Wi-Fi speed, backed by a
punchy note of at most eight words and at most 100 characters, all inside
180 characters.

Three original candidates were drafted:
  1. Tectonic — Continents drift faster than my homepage loads.
  2. Archaeological — My downloads arrive as historical artefacts now.
  3. Semaphore — Two flags would deliver this email sooner.

Candidate 1 is the entry: the tightest word (one geological adjective doing
all the work), the most specific comparison (continental drift, famously
measured in centimetres per year, beating a homepage), and the biggest
instant laugh for the fewest words. Candidate 2 is vivid but longer;
candidate 3's flags need a beat of decoding that candidate 1 does not.
"""

import os
from pathlib import Path

WORD = "Tectonic"
NOTE = "Continents drift faster than my homepage loads."
ENTRY = f"{WORD}\n{NOTE}"


def main() -> None:
    assert WORD and " " not in WORD and "\n" not in WORD, "exactly one word"
    assert WORD.isalpha(), "the word is letters only, no punctuation tricks"
    assert 1 <= len(NOTE.split()) <= 8, f"note is {len(NOTE.split())} words, limit is 8"
    assert len(NOTE) <= 100, f"note is {len(NOTE)} characters, limit is 100"
    assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters, limit is 180"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
