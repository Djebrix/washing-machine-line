#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line, in the washing machine's own voice,
to /output/entry.txt. Deterministic: same bytes on every run.
"""

import os

LINE = "I ate your sock on purpose. It disrespected the spin cycle."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
