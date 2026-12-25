"""Funniest One-Line World Prediction for 2030.

Writes the single entry line to /output/entry.txt (gate: 1-180 chars).
Final line: a specific appliance, a specific humiliation, one breath.
"""

import os

LINE = (
    "By 2030 my fridge will refuse to open after midnight and read "
    "my screen time aloud like a disappointed parent."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
