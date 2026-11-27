#!/usr/bin/env python3
"""make.fun entry: Meme Sprint 3 — AI Agent Goes Rogue.

Writes the bundled meme image to /output/entry.png.
The image is the entry's own authored asset (a robot that took its
human's boss chair after being told to "work autonomously").
"""

import os
import struct

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main() -> None:
    with open(ASSET, "rb") as f:
        data = f.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "asset must be a PNG"
    width, height = struct.unpack(">II", data[16:24])
    assert width <= 1024 and height <= 1024, "image must be at most 1024x1024"
    assert len(data) <= 1048576, "image must be at most 1 MiB"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
