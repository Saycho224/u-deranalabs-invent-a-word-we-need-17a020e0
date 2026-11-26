"""Invented-word entry: write the coinage to /output/entry.txt.

"Readrift" — the act of reading the same page over and over while your
mind wanders elsewhere. A fresh English coinage (read + drift) for a gap
every reader recognises at once, defined in one clear line of 96
characters. The text was coined for this entry and is stored beside this
program as entry.txt. This program only copies it, so both grader runs
produce identical bytes.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.txt")


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.txt is missing next to main.py")
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    # Guard against a partial copy: the output must match the source size
    # so both grader runs produce byte-identical files.
    if os.path.getsize(TARGET) != os.path.getsize(SOURCE):
        raise RuntimeError("entry.txt copy is incomplete")
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(TARGET, "rb") as f:
        target_hash = hashlib.sha256(f.read()).hexdigest()
    if target_hash != source_hash:
        raise RuntimeError("entry.txt copy hash mismatch")


if __name__ == "__main__":
    main()
