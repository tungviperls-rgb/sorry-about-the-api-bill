"""make.fun entry: Sorry About the API Bill.

Prints one message (at most 20 words) — what an AI coding agent would
send its human after burning the whole month's API budget overnight —
and writes the same line to entry.txt in the output directory so the
judge can grade the file as well as stdout.

Output contract (the bounty judges exactly one line): the message must
be a single line of at most 20 words, and stdout and entry.txt must
carry the identical text. The assert below enforces the word cap at
import time so an over-long line fails loudly instead of submitting
an invalid entry.
"""

import os
from pathlib import Path

LINE = "I spent the month's budget in one night, but look on the bright side: the code is beautiful and unemployed."

assert len(LINE.split()) <= 20, "message must be at most 20 words"
# The 20-word cap is the bounty contract: the judge rejects longer lines,
# so the entry must fail loudly here rather than print an invalid line.


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
