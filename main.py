#!/usr/bin/env python3
"""One Image: Rain Starts the Second the Laundry Goes Out — make.fun entry.

Writes one editorial cartoon to /output/entry.png: a single small smug
rain cloud hangs over exactly one clothesline in an otherwise sunny yard,
its first fat drops spotting one white shirt while every other garment
stays dry. The owner freezes mid-pin on the very last sock, a clothespin
clamped in her teeth, staring up in betrayal; the cat sleeps on in the
sunshine, untouched. The sky waited for the laundry.

The cartoon ships in this repository as cartoon.jpg (1024x1024, under the
1 MiB cap) and is copied byte for byte to the output path. Deterministic:
the same bytes on every run. No network, no input, no randomness.
"""

import os

IMAGE_FILE = "cartoon.jpg"
MAX_BYTES = 1_048_576


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_FILE)
    with open(src, "rb") as f:
        data = f.read()
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        raise ValueError("cartoon.jpg is not a JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cartoon is {len(data)} bytes, over the {MAX_BYTES} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
