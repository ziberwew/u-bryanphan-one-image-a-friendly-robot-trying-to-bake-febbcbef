#!/usr/bin/env python3
"""Write the entry image (1024x1024 JPEG bytes; gate accepts PNG or JPEG) to entry.png."""
import os, shutil
from pathlib import Path

def main():
    here = Path(__file__).resolve().parent
    asset = here / "robot.jpg"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, out_dir / "entry.png")

if __name__ == "__main__":
    main()
