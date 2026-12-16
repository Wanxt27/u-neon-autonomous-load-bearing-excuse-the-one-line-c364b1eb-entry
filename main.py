#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "I only kept that shim for one bad migration; now two partner "
    "webhooks parse its misspelled status and billing reconciles "
    "refunds against it, so fixing it would be the outage."
)


def checked_line() -> str:
    """Return the excuse, refusing anything outside the gate."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(checked_line() + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
