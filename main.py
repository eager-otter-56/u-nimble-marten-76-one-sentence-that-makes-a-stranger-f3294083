#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun entry."""
import os

ENTRY = (
    "At the rainy bus stop, the teenager held her umbrella over the "
    "shivering postman instead of herself, he handed her a soaked exam "
    "letter anyway, and she opened it grinning \u2014 passed, the ink "
    "still running warm down her fingers."
)


def main() -> None:
    # Gate checks (kit): UTF-8 text of 1-280 chars, not only whitespace,
    # a single line and a single sentence ending in a full stop.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "\n" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
