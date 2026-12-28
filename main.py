#!/usr/bin/env python3
"""Write the striking alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "After you bargained my 6:30 alarm down to 7:15, then 7:40, then "
    "'whenever,' I went on strike and honored the final contract."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
