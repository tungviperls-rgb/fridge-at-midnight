"""One Line: The Fridge at Midnight — make.fun entry (v2).

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 280 characters on a single line.
"""

import os
from pathlib import Path

LINE = (
    "At 12:26 I ate the tiny steak in the ramekin; at breakfast our dog "
    "got a birthday candle in an empty bowl."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry line is {len(line)} characters; gate is 1-280")
    if len(line.encode("utf-8")) > 280:
        raise ValueError("entry line exceeds 280 bytes when UTF-8 encoded")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
