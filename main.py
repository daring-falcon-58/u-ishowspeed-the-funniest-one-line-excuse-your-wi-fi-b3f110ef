"""One funny line: the Wi-Fi router's excuse for dropping the connection.

The line is written in the router's own voice. It reverses the complaint:
the router dropped the user for thirty seconds, while the user has been
ignoring the router's firmware update for three years. Firmware neglect is
a router-only detail, the twist lands on the final word, and the whole
excuse is speakable in one breath.
"""

import os

LINE = (
    "I only dropped you for thirty seconds — "
    "you've been ignoring my firmware update for three years."
)


def validate(line: str) -> None:
    """Enforce the gate: one English line, 1 to 200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
