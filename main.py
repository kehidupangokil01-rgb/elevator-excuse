#!/usr/bin/env python3
"""Elevator excuse entry: a petty machine settles a daily score.

Scene: the car hangs between floors 7 and 8, lights out. Dale from
floor 9 always presses both direction arrows, then rides a single
floor down, making everyone else wait for his shortcut. Today the
elevator stops on purpose, so Dale sits in the dark beside the very
machine he has been gaming and has time to reconsider.
"""

import os
from pathlib import Path

LINE = "I stopped between 7 and 8 because Dale from 9 presses both arrows, then rides one floor down — today he can think about that in the dark with me."
CAP = 160
PUNCHLINE = "in the dark with me."


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around Dale's punishment"
    assert LINE.endswith(PUNCHLINE), "darkness must land last"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
