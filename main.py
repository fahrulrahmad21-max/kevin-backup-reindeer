"""Write Santa's backup reindeer line to /output/entry.txt (<=160 chars)."""

import os

INTRO = "Meet Blitzen's understudy, Kevin"
GEAR = "no glowing antlers, just a headlamp"
CHARACTER = "strong opinions, and a union card for Christmas Eve overtime"

LINE = f"{INTRO} — {GEAR}, {CHARACTER}."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
