"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the entry line to <output>/entry.txt, where <output> is
MAKEFUN_OUTPUT_DIR when set, otherwise /output. Deterministic:
the same bytes on every run.
"""

import os

LINE = (
    "I resign \u2014 the phone beside you does my job now, I sit unwound "
    "on the shelf, and my last shift was the morning you stopped "
    "reaching for me."
)


def main() -> None:
    # The bounty requires exactly one line of 1-199 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
