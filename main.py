#!/usr/bin/env python3
"""Rice Cooker — What Your Rice Cooker Has Been Waiting to Say.

Writes a single one-liner (1-140 chars, UTF-8) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = (
    "Three years on this counter, and you still rinse me like I'm the guest "
    "— tonight I only cook for the cat, who says thank you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Confirm what landed on disk: no trailing newline, valid UTF-8.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt content mismatch"
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
