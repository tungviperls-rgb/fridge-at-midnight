"""One Line: The Fridge at Midnight — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 280 characters.
"""

import os
from pathlib import Path

LINE = (
    "At 12:30 I stood in the fridge light eating shredded cheese by the "
    "handful, which is how I learned our security camera has night vision."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry line is {len(line)} characters; gate is 1-280")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
