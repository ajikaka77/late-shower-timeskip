#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse."""

import os

LINE = (
    "Sorry I'm late - I stepped into the shower at 7:15 and stepped out "
    "with a mortgage, three kids and no memory of the years between."
)


def output_path():
    """Return the output file path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    out = output_path()
    # Ensure the output directory exists before writing entry.txt.
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.write("\n")


if __name__ == "__main__":
    main()
