#!/usr/bin/env python3
"""Write the 'Warm and Rusty' entry text to the make.fun output location."""

import argparse
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "The magician pulled a coin from the old busker's ear to gasps from "
    "the crowd, but the busker just chuckled and pulled two from the "
    "magician's — he had taught the boy that trick forty years ago, "
    "and his laugh came out warm and rusty."
)


def resolve_output_path(cli_output):
    """Resolve where entry.txt should be written.

    Order: --output argument, then MAKEFUN_OUTPUT_DIR, then
    /output/entry.txt with a local output/ fallback.
    """
    candidate = cli_output or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if candidate:
        path = Path(candidate)
        if path.suffix == ".txt":
            return path
        return path / "entry.txt"
    default = Path("/output/entry.txt")
    try:
        default.parent.mkdir(parents=True, exist_ok=True)
        if os.access(default.parent, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main():
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="Output file or directory.")
    args = parser.parse_args()

    out_path = resolve_output_path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    os.chmod(out_path, 0o644)

    # Byte-level self-check: re-read the written file and verify it.
    raw = out_path.read_bytes()
    decoded = raw.decode("utf-8")
    if decoded != ENTRY_TEXT:
        raise SystemExit("self-check failed: written text does not match")
    if not (1 <= len(decoded) <= 280):
        raise SystemExit("self-check failed: length out of 1-280 range")
    if not decoded.strip():
        raise SystemExit("self-check failed: text is only whitespace")
    if raw != ENTRY_TEXT.encode("utf-8"):
        raise SystemExit("self-check failed: byte mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
