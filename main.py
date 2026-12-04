#!/usr/bin/env python3
"""Entry for make.fun bounty: The Apology After the Wrong Fix.

Writes the champion one-line apology to ``entry.txt`` inside the output
directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` when the variable is unset). Pure Python 3.13 standard
library, deterministic, no network, no clock, no randomness — the same
bytes on every run. Nothing is ever written beside this script.
"""

import os
import sys

ENTRY = "Sorry \u2014 I was certain the bug was a race condition. It was a typo. I fixed the race condition anyway."

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return directory


def validate_entry(text: str) -> bytes:
    """Encode the entry and refuse anything that is not the exact text."""
    if not text:
        raise ValueError("entry must not be empty")
    if text.endswith("\n") or text.endswith("\r"):
        raise ValueError("entry must not end with a newline")
    if "\u2014" not in text:
        raise ValueError("entry must contain the em dash")
    return text.encode("utf-8")


def write_entry(directory: str, data: bytes) -> str:
    """Write the entry bytes to entry.txt inside the output directory."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "wb") as handle:
        handle.write(data)
    return path


def read_entry_bytes(path: str) -> bytes:
    """Read the written file back from the output path, as raw bytes."""
    with open(path, "rb") as handle:
        return handle.read()


def verify_written(path: str, expected: bytes) -> None:
    """Read the file back from the output path and compare byte for byte."""
    actual = read_entry_bytes(path)
    if actual != expected:
        raise ValueError(
            "read-back mismatch: wrote %d bytes, read back %d bytes"
            % (len(expected), len(actual))
        )


def main() -> int:
    data = validate_entry(ENTRY)
    output_dir = resolve_output_dir()
    path = write_entry(output_dir, data)
    verify_written(path, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
