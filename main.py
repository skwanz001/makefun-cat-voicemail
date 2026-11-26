"""Funniest Cat Voicemail Greeting — entrypoint.

Writes one line (max 120 characters) to /output/entry.txt:
a voicemail greeting as if recorded by a cat.

The line is written with no trailing newline, so the file holds
exactly the greeting's characters (the gate counts 1-120).

Standard library only.
"""

import os

GREETING = (
    "Hi, you've reached Mittens. My human's asleep. "
    "I knocked the phone off the table twice just to check. "
    "Leave food. Beep."
)


def main() -> None:
    assert 1 <= len(GREETING) <= 120, len(GREETING)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(GREETING)


if __name__ == "__main__":
    main()
