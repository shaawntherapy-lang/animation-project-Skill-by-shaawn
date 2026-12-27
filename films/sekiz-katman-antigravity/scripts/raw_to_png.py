#!/usr/bin/env python3
"""Reads raw RGB24 image data from stdin and writes an RGB PNG file."""

import sys
import numpy as np
from PIL import Image


def main() -> None:
    if len(sys.argv) != 4:
        sys.stderr.write("Usage: raw_to_png.py <width> <height> <out.png>\n")
        sys.exit(1)
    w = int(sys.argv[1])
    h = int(sys.argv[2])
    out_path = sys.argv[3]
    expected = w * h * 3
    data = sys.stdin.buffer.read(expected)
    if len(data) != expected:
        sys.stderr.write(f"Expected {expected} bytes, got {len(data)}\n")
        sys.exit(2)
    arr = np.frombuffer(data, dtype=np.uint8).reshape((h, w, 3))
    Image.fromarray(arr, mode="RGB").save(out_path, compress_level=4)


if __name__ == "__main__":
    main()
