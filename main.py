"""Santa's backup reindeer, named in one line.

The joke is the name itself, so the program stays out of its way:
it writes the single entry line and nothing else.
"""

import os

ENTRY = "Regift — Santa's backup reindeer, returned twice, still in his original harness."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
