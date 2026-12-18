"""One Line: The Fridge at Midnight.

Writes one funny sentence about opening the fridge at midnight to
/output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = (
    "I opened the fridge at midnight and found last night's me had "
    "labelled everything 'DO NOT EAT', so I ate it standing in the dark, "
    "out of respect for the stranger who wrote it \u2014 me, yesterday."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
