#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes exactly one line (at most 200 characters) to /output/entry.txt:
an excuse for being late that is funny, unexpected and tight enough to
retell to a friend.

Pure Python standard library only: no network, no randomness, no clock,
fully deterministic. Run with `python3 main.py` or `python3 main.py --check`.
"""
import os
import sys

EXCUSE = "My smart fridge locked the door until I admitted the milk expired in 2021."
CHAR_LIMIT = 200


def why_invalid(text):
    """Return a reason the line is invalid, or None when it is fine."""
    if not text or not text.strip():
        return "empty or whitespace only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if len(text) > CHAR_LIMIT:
        return "over the 200 limit"
    if "\n" in text or "\r" in text:
        return "more than one line"
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        return "contains a link"
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            return "control character"
    return None


def entry_path():
    """Resolve the output path from MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not base or not base.strip():
        base = "/output"
    return os.path.join(base, "entry.txt")


def write_excuse():
    """Validate the excuse, write it, then read it back and verify."""
    problem = why_invalid(EXCUSE)
    if problem is not None:
        raise SystemExit(f"refusing to write invalid excuse: {problem}")
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        raise SystemExit("read-back mismatch after writing entry.txt")
    return path


def check():
    """Verify the entry against the competition's gate, then print a report."""
    problem = why_invalid(EXCUSE)
    if problem is not None:
        print(f"CHECK FAILED: {problem}")
        return 1
    words = EXCUSE.split()
    print(f"chars: {len(EXCUSE)} (limit {CHAR_LIMIT})")
    print(f"words: {len(words)}")
    print(f"lines: 1")
    print(f"entry: {EXCUSE}")
    sentence_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "sentence.txt")
    try:
        with open(sentence_path, encoding="utf-8") as handle:
            sentence = handle.read()
    except FileNotFoundError:
        print("CHECK FAILED: sentence.txt not found next to main.py")
        return 1
    if sentence != EXCUSE + "\n":
        print("CHECK FAILED: sentence.txt does not match EXCUSE")
        return 1
    print("sentence.txt: matches EXCUSE")
    print("CHECK OK")
    return 0


def main(argv):
    if len(argv) > 1 and argv[1] == "--check":
        return check()
    path = write_excuse()
    print(f"wrote {path} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
