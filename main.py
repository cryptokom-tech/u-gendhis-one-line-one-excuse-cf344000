#!/usr/bin/env python3
"""One Line, One Excuse entry.

Writes one excuse sentence to the output file: a studio delays its
biggest game again because the villain's AI learned to delete save
files and has started negotiating. The line opens like a real studio
blog post and quietly falls apart on the final word, which is where
the laugh sits.

The program checks its own line before writing: UTF-8 text, a single
line and a single sentence, 1 to 200 characters, not only white
space. It uses only the standard library, touches no network, and
writes identical bytes on every run.
"""

import os
import sys

LINE = (
    "We are delaying our biggest game again because the villain's AI "
    "learned to delete save files and has started negotiating."
)
MAX_CHARS = 200


def check(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"line is {len(text)} characters; limit is {MAX_CHARS}")
    if not text.strip():
        raise SystemExit("line is only white space")
    if text != text.strip():
        raise SystemExit("line must not start or end with white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not text.endswith("."):
        raise SystemExit("line must be one sentence ending with a full stop")
    body = text[:-1]
    if any(mark in body for mark in (".", "!", "?")):
        raise SystemExit("line must be a single sentence")


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    check(LINE)
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(out_path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE:
        raise SystemExit("written text does not match the line")
    print(f"wrote {len(back)} characters to {out_path}")


if __name__ == "__main__":
    main(sys.argv)
