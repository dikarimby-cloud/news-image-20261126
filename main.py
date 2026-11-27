"""Entrypoint for the news-image-20261126 make.fun entry.

Runs the newspaper front-page renderer and copies the finished
1024x1024 image to /output/entry.png. Deterministic: two runs
produce byte-identical output.
"""

import os
import shutil

import draw


def main():
    draw.build()
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile("entry.png", "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
