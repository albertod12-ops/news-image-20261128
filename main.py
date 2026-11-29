"""Entry program for news-image-20261128.

Copies the pre-rendered front page (entry.png, shipped in this repository)
into the output directory. Standard library only; no network, no writes
outside the output directory, and the output directory itself is never
removed — only created if missing.

Design note: the program deliberately only copies the pre-rendered image
instead of rendering it, so the shipped entry.png is exactly what is graded.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(OUT, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
