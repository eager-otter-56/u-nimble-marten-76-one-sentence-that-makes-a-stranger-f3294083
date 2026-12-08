#!/usr/bin/env python3
"""Write the Smile push entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
import stat

ENTRY = (
    "The magician pulled a coin from the old busker's ear to gasps from the "
    "crowd, but the busker just chuckled and pulled two from the magician's "
    "\u2014 he had taught the boy that trick forty years ago, and his laugh "
    "came out warm and rusty."
)


def main() -> None:
    # Gate: 1-280 characters, UTF-8, not only whitespace, single sentence.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is whitespace only"
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    assert back == ENTRY, "read-back mismatch"
    assert 1 <= len(back) <= 280
    # Byte-level check: the file on disk must be exactly the entry text.
    with open(path, "rb") as fh:
        raw = fh.read()
    assert raw == ENTRY.encode("utf-8"), "byte mismatch on disk"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)}"


if __name__ == "__main__":
    main()
