# SPDX-License-Identifier: MIT
"""Write one line, spoken by a suitcase after the trip, to /output/entry.txt."""

import os

LINE = (
    "You sat on me to zip in shoes you never wore, "
    "blamed me for the overweight fee, and left me by the door "
    "unopened all week. Again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
