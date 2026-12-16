#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the bundled 1024x1024 picture to entry.png in the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).with_name("picture.jpg"), output_dir / "entry.png")


if __name__ == "__main__":
    main()
