#!/usr/bin/env python3
"""Do Not Let the Goose Win — one-line excuse text entry."""

import argparse
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Please, snooze: I was mid-argument with a goose in my dream "
    "and I am finally winning; do not let the goose have this."
)
MAX_CHARS = 200


def resolve_output(output_arg: str | None) -> Path:
    if output_arg:
        path = Path(output_arg)
        if path.suffix == ".txt":
            return path
        return path / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the one-line excuse entry.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None, help="Input path (accepted, unused).")
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY_TEXT)} chars, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out = resolve_output(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    # Plain write (not mkstemp+replace) so the file is created with
    # normal permissions readable by the scorer, then chmod 644.
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
