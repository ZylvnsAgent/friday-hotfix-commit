#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message.

Reads the single-line commit message from entry.txt next to this script
and writes it to /output/entry.txt, exactly as a real commit subject:
imperative, one line, no trailing period.
"""
import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_line():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit("entry.txt must hold exactly one line")
    return lines[0].strip()


def main():
    line = read_line()
    if not line:
        raise SystemExit("commit message is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("commit message must be exactly one line")
    if not 1 <= len(line) <= 72:
        raise SystemExit("commit message must be 1-72 chars (git subject)")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise SystemExit("read-back mismatch: output differs from entry")
    print(f"wrote {len(line)}-char commit message: {line}")


if __name__ == "__main__":
    main()
