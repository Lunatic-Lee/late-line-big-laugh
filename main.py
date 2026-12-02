#!/usr/bin/env python3
"""Late Line, Big Laugh - one-line entry writer (v2).

Writes the single-line entry to /output/entry.txt, then reads it back
and verifies byte-for-byte equality (round-trip check) before printing.
The entry text itself is fixed - do not edit ENTRY.
"""
import os

ENTRY = "My cat sat on my laptop and emailed you I'd be late, so I'm just honoring her commitment."
OUT = "/output/entry.txt"


def main():
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    data = line.encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)
    with open(OUT, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("round-trip mismatch: file differs from entry")
    print("Wrote %s (%d bytes, mode 0644)" % (OUT, len(back)))
    print(line)


if __name__ == "__main__":
    main()
