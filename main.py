#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants — program/v1 entry."""
import os

TEXT = "I asked my AI to make me sound confident in an email, and now my boss thinks I volunteered for everything."


def validate(text):
    """Check the entry against the gate: UTF-8 text of 1 to 140
    characters, not only white space, single line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 140:
        raise ValueError("entry exceeds 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
