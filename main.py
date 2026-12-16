#!/usr/bin/env python3
"""Loaf achieved: the flour-dusted robot hoists its sourdough.

The picture ships beside this file as picture.jpg (1024x1024);
running the program places it at entry.png for the judge.
"""

import os
import shutil


def present() -> None:
    """Copy the bundled picture into the output folder."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    if os.path.getsize(source) > 1048576:
        raise ValueError("picture is over the 1 MiB gate")
    # The judge reads entry.png from the harness folder.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(source, os.path.join(folder, "entry.png"))


if __name__ == "__main__":
    present()
