"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about a phone dying at 1% battery to
/output/entry.txt. The joke personifies the phone just long enough
for a deathbed farewell, then spends that farewell on the most
familiar, badly timed notification it owns.
"""

import os

LINE = "At 1%, my phone's last words are 'Storage almost full.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
