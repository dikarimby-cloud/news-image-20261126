"""Entrypoint for the news-image-20261126 make.fun entry.

The entry image is rendered once, ahead of time, by draw.py (Pillow)
and committed to the repo as entry.png. At grade time this program
does NOT render anything: it only copies the pre-rendered entry.png
into $MAKEFUN_OUTPUT_DIR (default /output).

Why: the grader sandbox runs `python3 -P -s main.py` with no network
and no guarantee that Pillow or the DejaVu fonts are installed. A
stdlib-only copy keeps the grade run trivially reliable, and copying
a fixed file is byte-identical on every run (deterministic).
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    print(f"wrote {dest}")


if __name__ == "__main__":
    main()
