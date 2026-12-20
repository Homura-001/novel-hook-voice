#!/usr/bin/env python3
"""Identify a submitted UTF-8 draft or compare two local drafts. No network or writes."""

import argparse
from hashlib import sha256
from pathlib import Path
import sys


def inspect_draft(path: Path) -> bytes:
    data = path.read_bytes()
    text = data.decode("utf-8-sig")
    if not text.strip() or "\0" in text:
        raise ValueError(f"{path.name}: expected nonempty plain text")
    print(f"{path.name} | {len(text)} characters (including whitespace, excluding BOM)")
    print(f"SHA-256: {sha256(data).hexdigest()}")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path, help="current plain-text file")
    parser.add_argument("--compare", type=Path, help="saved submission; exit 1 if different")
    args = parser.parse_args()
    try:
        current = inspect_draft(args.draft)
        if args.compare is not None:
            submitted = inspect_draft(args.compare)
            if current != submitted:
                print("DIFFERENT: check the submitted version again.")
                return 1
            print("IDENTICAL: local files only; no detector result inferred.")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())
