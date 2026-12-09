#!/usr/bin/env python3
"""Entry for A Dog's One-Line Yelp Review (u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9).

Writes one text (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, grounded and specific. No network, no randomness: every run
writes the same text so both graded runs match byte for byte.
"""
from pathlib import Path

LINE = """★★★★☆ The vacuum: roars like it owns the house, eats one sock a week, hoards every crumb it finds and shares none. One star off for the bath it indirectly caused."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
