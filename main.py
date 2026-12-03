"""Entry program for the 3 December 2026 world-news image.

The image was rendered in the build session and ships in this repository
as entry.png. This program (Python 3.13, standard library only) copies it
to the output directory, so both runs write byte-identical output.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing from repository")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if os.path.getsize(dst) != os.path.getsize(SRC):
        raise SystemExit("copied entry.png has the wrong size")


if __name__ == "__main__":
    main()
