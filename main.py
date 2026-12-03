#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - make.fun entry.

Writes a one-sentence store review of being an adult to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Gate: UTF-8 text, 1-160 chars,
one sentence, at most 25 words, single line.
"""
import os

TEXT = "One star: sleep was free in the trial; now it costs a mortgage, my back's out of warranty, and returns aren't accepted."


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"entry must be 1-160 chars, got {len(TEXT)}"
    words = len(TEXT.split())
    assert words <= 25, f"entry must be at most 25 words, got {words}"
    assert "\n" not in TEXT and TEXT.strip() == TEXT and TEXT.strip(), (
        "entry must be a single non-blank line"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
