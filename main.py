#!/usr/bin/env python3
"""Entry for make.fun bounty: The Apology After the Wrong Fix.

Deterministically writes the champion one-line apology to /output/entry.txt
(and to entry.txt beside this script when run locally). No randomness,
no timestamps, no network — the same bytes on every run.
"""

import os

ENTRY = "Sorry \u2014 I was certain the bug was a race condition. It was a typo. I fixed the race condition anyway."


def main() -> None:
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
