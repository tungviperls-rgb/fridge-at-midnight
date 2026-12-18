#!/usr/bin/env python3
"""One Line: The Fridge at Midnight (v6) - make.fun entry.

Writes the winning one-sentence line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, or /output by default) and prints it.
"""

import os

LINE = (
    "At 12:11 I found my surprise birthday cake behind the lettuce, "
    'so tomorrow I must act shocked at "Surprise, Mark!" for the '
    "second time."
)
GATE = 280
MARGIN = 5


def validate(line: str) -> None:
    assert line.strip() == line and line, "line must be non-empty, unpadded"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.isascii(), "line must be ASCII so chars == bytes"
    assert line.endswith("."), "line must be a complete sentence"
    # One sentence: the only terminal punctuation is the final period
    # (the quoted "Surprise, Mark!" is cake lettering, not a sentence).
    assert line.count(".") == 1, "line must be a single sentence"
    assert len(line) <= GATE - MARGIN, f"over gate: {len(line)} chars"
    byte_count = len(line.encode("utf-8"))
    assert byte_count <= GATE - MARGIN, f"over gate: {byte_count} bytes"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, {len(LINE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
