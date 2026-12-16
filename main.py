"""Load-Bearing Excuse: one line, written to /output/entry.txt for the judge.

The excuse: a "temporary" workaround that production now leans on, so
pulling it out would take real services down with it.
"""

import os

LINE = (
    "I labelled it temporary, but now three services, two cron jobs and an "
    "undocumented billing rule lean on it — removing it isn't cleanup, "
    "it's a controlled demolition."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
