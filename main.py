"""One Line: The Funniest Excuse for Being Late to Work (max 160 characters).

Writes one original excuse line to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late — my cat sat on my keys, promoted herself to "
    "manager, and refused to approve my leaving until I'd served "
    "her breakfast."
)


def validate(line: str) -> str:
    """Return the stripped line, enforcing the one-line / 160-char rules."""
    cleaned = line.strip()
    assert cleaned, "line must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, (
        "line must be a single line"
    )
    assert len(cleaned) <= 160, (
        f"line is {len(cleaned)} characters, over the 160 limit"
    )
    return cleaned


LINE = validate(LINE)


def main() -> None:
    # Re-validate right before writing so /output/entry.txt can never
    # contain more than one line or exceed 160 characters.
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
