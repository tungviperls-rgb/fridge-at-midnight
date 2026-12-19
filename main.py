#!/usr/bin/env python3
"""One Line: The Fridge at Midnight (v7) - make.fun entry.

Writes the winning one-sentence line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, or /output by default) and prints it.
"""

import os

LINE = (
    "At 12:14 Dad and I met at the fridge, both holding empty water "
    "glasses, and silently split the last two meatballs like burglars "
    "who lived here."
)
GATE = 280
MARGIN = 5


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    assert line.strip() == line and line, "line must be non-empty, unpadded"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.isascii(), "line must be ASCII so chars == bytes"
    assert line.endswith("."), "line must be a complete sentence"
    # One sentence: the only terminal punctuation is the final period.
    assert line.count(".") == 1, "line must be a single sentence"
    assert "!" not in line and "?" not in line, "no extra sentence enders"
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
