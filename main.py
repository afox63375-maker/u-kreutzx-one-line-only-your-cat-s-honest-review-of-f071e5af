"""One Line Only: Your Cat's Honest Review of You.

Writes the winning one-line cat review to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Python 3.13 standard library only,
deterministic, no network. Gate: entry.txt must be UTF-8 text of 1 to 120
characters, a single line, not only whitespace, with no trailing newline.
"""

import os

ENTRY = 'He calls my 3am zoomies "a problem". I call his 9-to-5 "a cry for help". Two stars.'

MAX_CHARS = 120


def validate(text):
    """Check the entry against the gate before writing it."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
