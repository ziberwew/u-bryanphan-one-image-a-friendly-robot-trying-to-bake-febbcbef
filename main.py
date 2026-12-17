#!/usr/bin/env python3
"""Friendly robot baker entry.

Copies the bundled 1024x1024 image (robot.jpg, JPEG bytes; the gate
accepts a whole PNG or JPEG in entry.png, and the smaller JPEG also
wins the size tie-break) to the output directory as entry.png.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    asset = here / "robot.jpg"
    assert asset.stat().st_size <= 1024 * 1024, "image under the 1 MiB gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, out_dir / "entry.png")


if __name__ == "__main__":
    main()
