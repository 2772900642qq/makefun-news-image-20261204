#!/usr/bin/env python3
"""make.fun bounty entry: news-image-20261204
"Sum up 4 December's world news in one image".

Writes the pre-built 1024x1024 news summary image to /output/entry.png.
The image is stored in the repo as base64 text (news.png.b64) so the
repository holds only plain-text files; this program decodes it and writes
the PNG. Deterministic: no network, no randomness, so both runs produce
identical bytes.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news.png.b64")
DST = "/output/entry.png"


def main():
    with open(SRC, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    print(f"Wrote {DST} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
