"""One Line: The Funniest Excuse for Being Late to Work (max 160 characters).

Writes one original excuse line to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late — my cat sat on my keys, promoted herself to "
    "manager, and wouldn't approve my leaving until I'd served her "
    "breakfast."
)

assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
