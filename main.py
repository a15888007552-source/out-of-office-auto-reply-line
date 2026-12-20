#!/usr/bin/env python3
"""Write the one-line out-of-office auto-reply entry to /output/entry.txt."""

import os

LINE = (
    "I'm out of office until Monday. Your email has been received, "
    "admired for its confidence, and scheduled for the exact moment "
    "it stops being urgent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Make the output world-readable: the grader may collect
    # /output/entry.txt as another user.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
