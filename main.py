"""The Printer's Defence — one excuse, from the printer itself.

The office printer has jammed five minutes before the big deadline.
This program writes its first-person defence, and nothing else, to
entry.txt inside the output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "In my defence, I saw FINAL_v7_REAL, knew v8 was coming, "
    "and jammed to save us both the embarrassment."
)


def excuse() -> str:
    """The defence itself: one line, first person, under the 200 cap."""
    assert 1 <= len(EXCUSE) <= 200
    return EXCUSE


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
