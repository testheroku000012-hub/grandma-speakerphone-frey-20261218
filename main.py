#!/usr/bin/env python3
"""Write the group-chat reply entry to /output/entry.txt.

Mechanism: the next message becomes personally expensive (reading the
whole thread aloud to Grandma on speakerphone), so the chat stops itself.
13 words, within the 25-word brief and the 1-280 character gate.
"""

import os

ENTRY = (
    "Warning: whoever types next reads this entire thread aloud "
    "to Grandma on speakerphone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
