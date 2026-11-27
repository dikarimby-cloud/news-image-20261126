"""Entrypoint for the news-image-20261126 make.fun entry.

Runs the newspaper front-page renderer and writes the finished
1024x1024 image to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Deterministic: two runs produce byte-identical output.
"""

import os
import sys

# The grader runs `python3 -P -s /bot/main.py`: safe-path mode does NOT
# put the script's own directory on sys.path, so `import draw` fails
# unless we add it explicitly.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    draw.build(out_path)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
