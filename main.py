"""One Line: The Fridge at Midnight - make.fun entry (v4).

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output) and prints it.
"""

import os
from pathlib import Path

LINE = (
    "At 12:07 I opened the fridge and ate only the G off Greg's "
    "birthday cake, so tomorrow the office would celebrate a man "
    "named reg."
)


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition gate.

    Counts characters and UTF-8 bytes separately (a smart quote or em
    dash costs extra bytes), rejects stray whitespace, and holds the
    line to the 82-160 byte target band, well under the 280 gate.
    """
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip() and "  " not in line, "stray whitespace"
    assert line.isascii(), "non-ASCII characters inflate the byte count"
    assert 1 <= len(line) <= 275, f"entry is {len(line)} chars; gate is 280"
    assert 82 <= len(line.encode("utf-8")) <= 160, "outside 82-160 byte band"
    assert line.endswith("."), "entry should end as a complete sentence"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
