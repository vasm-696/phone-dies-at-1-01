"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about a phone dying at 1% battery to
/output/entry.txt. The joke leans on the familiar paradox that 1%
can somehow last for hours, then lands the punchline on the one
moment the phone reliably chooses to give up: the second its
owner actually needs directions.
"""

import os

LINE = "At 1%, my phone can live for hours — then dies the second I need directions."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
