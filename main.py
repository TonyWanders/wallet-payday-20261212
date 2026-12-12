"""Wallet-after-payday entry for make.fun.

Writes one honest line, at most 200 characters, in the wallet's own
voice the day after payday. The text is fixed, so every run produces
exactly the same bytes.
"""

import os
import sys

ENTRY = (
    "Yesterday I held your full salary; today, after rent, your "
    "cousin's wedding envelope and one 'small' shawarma, I'm "
    "guarding \u20a6350 like it's the family land."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path):
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def default_output():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("-h", "--help"):
        sys.stdout.write("usage: main.py [OUTPUT_PATH]\n")
        return
    if len(args) > 1:
        raise SystemExit("usage: main.py [OUTPUT_PATH]")
    target = args[0] if args else default_output()
    write_entry(target)


if __name__ == "__main__":
    main()
