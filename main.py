"""The Solana One-Liner Open — entry program.

Writes a single original line of copy pitching Solana to
/app/output or MAKEFUN_OUTPUT_DIR, as /output/entry.txt.
Python 3, standard library only, no network access.
"""

import os

LINE = (
    "On Solana, money moves at the speed of a text \u2014 "
    "there before you've finished saying you sent it."
)


def main():
    # The gate requires one line of 1-200 characters, not only whitespace.
    if not (1 <= len(LINE) <= 200):
        raise ValueError("line must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
