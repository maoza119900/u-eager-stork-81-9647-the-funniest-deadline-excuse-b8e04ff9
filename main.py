#!/usr/bin/env python3
"""Write the deadline-excuse entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib-only: no clock, random, network, or file reads.
The entry is 116 characters, one line, no trailing newline.
Entry sha256: d7f0c73988066ed4f3ba7439103ab64abb100abda21e4a8c3125d747074e28c3
"""

import os

ENTRY = "I was halfway through when my toddler locked me in the bathroom and slid a crayon under the door like a ransom note."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if output_dir.endswith(".txt"):
        path = output_dir
        directory = os.path.dirname(path)
    else:
        directory = output_dir
        path = os.path.join(directory, "entry.txt")
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
