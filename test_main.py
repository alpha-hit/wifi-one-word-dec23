#!/usr/bin/env python3
"""Format checks for the wifi-one-word entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import ENTRY, NOTE, WORD


def test_entry_format() -> None:
    assert WORD and len(WORD.split()) == 1, "exactly one word"
    assert WORD.isalpha(), "the word is letters only"
    assert "\n" not in WORD and " " not in WORD, "no spaces or line breaks in the word"
    assert 1 <= len(NOTE.split()) <= 8, f"note is {len(NOTE.split())} words, limit is 8"
    assert len(NOTE) <= 100, f"note is {len(NOTE)} characters, limit is 100"
    assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters, limit is 180"
    assert ENTRY == f"{WORD}\n{NOTE}", "word first, then the note"
    assert ENTRY.isascii(), "entry is in English (plain ASCII)"


def test_program_writes_entry() -> None:
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    assert result.stdout.strip() == ENTRY


if __name__ == "__main__":
    test_entry_format()
    test_program_writes_entry()
    print(
        f"OK: one word ({WORD!r}), note {len(NOTE.split())} words / "
        f"{len(NOTE)} characters (limits 8 / 100), "
        f"entry {len(ENTRY)} characters (limit 180), entry.txt written"
    )
