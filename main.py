#!/usr/bin/env python3
"""Write the one-line entry text to the requested output location.

Output resolution: a ``--output`` ending in ``.txt`` is the file itself,
any other ``--output`` is a directory receiving ``entry.txt``; with no
``--output``, ``MAKEFUN_OUTPUT_DIR/entry.txt`` is used, else
``/output/entry.txt``. The text is written exactly, with no trailing
newline, and the file mode is set to 0o644 so the scorer can read it.
"""

import argparse
import os
import sys

ENTRY_TEXT = 'Please, snooze: I was mid-argument with a goose in my dream and I am finally winning; do not let the goose have this.'
MAX_CHARS = 200


def resolve_output_path(output_arg):
    """Return the file path to write, honouring --output and fallbacks."""
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--input", dest="input", default=None,
                        help="Input path (accepted for the runner contract; unused).")
    parser.add_argument("--output", dest="output", default=None,
                        help="Output .txt file, or a directory for entry.txt.")
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(f"entry text exceeds {MAX_CHARS} characters", file=sys.stderr)
        return 1

    out_path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
