"""Hot Take - make.fun entry.

Reads the one-line hot take from entry.txt next to this file and writes
it to entry.txt in MAKEFUN_OUTPUT_DIR (fallback /output).
Deterministic, stdlib only, no network, no clock.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8", newline="") as f:
        line = f.read()
    if not line or line != line.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) in (0x00A0, 0x200B, 0xFEFF) for ch in line):
        raise SystemExit("entry must not contain invisible characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("entry must not contain control characters")
    if not 1 <= len(line) <= 199:
        raise SystemExit("entry must be 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("written entry.txt does not match entry.txt")
    # sandbox umask can leave the file unreadable to the grader; force 0644
    os.chmod(path, 0o644)
    sys.stdout.write("wrote %d characters to %s\n" % (len(line), path))


if __name__ == "__main__":
    main()
