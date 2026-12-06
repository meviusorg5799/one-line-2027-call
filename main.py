#!/usr/bin/env python3
"""Write the one-line 2027 prediction to /output/entry.txt.

Reads entry.txt beside this script, validates the competition gate
(UTF-8 text, 1-200 characters, not only whitespace, exactly one
sentence), and writes it plus a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_CHARS = 200


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    text = text.strip()
    if not text:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the 200 limit",
            file=sys.stderr,
        )
        return 1

    # Exactly one sentence: a single terminal period, no other sentence ends.
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if any(mark in text for mark in ("!", "?", "\n")):
        print(
            "error: entry must be exactly one sentence "
            "(no '!', '?', or line breaks)",
            file=sys.stderr,
        )
        return 1

    out_path = OUTPUT_DIR / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
