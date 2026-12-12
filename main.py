#!/usr/bin/env python3
"""Write one honest line from a wallet the day after payday."""
import os
from pathlib import Path

LINE = (
    "Payday made me rich for nine hours: $1,450 rent left at midnight, "
    "$212 finally repaid your sister from March, $38 of 'self-care' sushi "
    "finished me — ask the couch for bus fare."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        raise ValueError("line must be a single line of 1-199 characters")
    # Accepted for harness compatibility; the entry itself is deterministic.
    _ = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
