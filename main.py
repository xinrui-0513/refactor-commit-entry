#!/usr/bin/env python3
"""3 A.M. Refactor Commit Message entry: writes one line to /output/entry.txt."""
import os
NOTE = "Renamed every variable at 3 a.m. so the code finally says what it means; tests pass, and so does my conscience, probably."
assert 1 <= len(NOTE) <= 160, "entry must be 1 to 160 characters"
assert len(NOTE.split()) <= 25, "entry must be about 25 words"
assert "3 a.m." in NOTE, "entry must read like a 3 a.m. commit"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
