"""One Line: The Fridge at Midnight - make.fun entry (v3).

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output) and prints it.
"""

import os
from pathlib import Path

LINE = (
    '"Just water," he whispered at 12:07, so I, the cheesecake, '
    "showed him his own fork marks from dinner."
)


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 275, f"entry is {len(line)} chars; gate is 280"
    assert len(line.encode("utf-8")) <= 275, "entry exceeds 275 UTF-8 bytes"
    assert line.endswith("."), "entry should end as a complete sentence"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
