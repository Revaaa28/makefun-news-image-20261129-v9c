#!/usr/bin/env python3
"""Hand the finished ni29 v9.1 poster to the make.fun harness.

The artwork is rendered ahead of time and stored in this repository as
``entry.png``, right beside this script.  All the program has to do at
run time is place a copy of that picture into the folder the harness
names through the ``MAKEFUN_OUTPUT_DIR`` environment variable, keeping
the file name ``entry.png``.  Nothing beyond the Python 3 standard
library is needed, and the script locates its own folder through
``__file__`` so it works no matter where it is invoked from.
"""

import os
import shutil
from pathlib import Path


def deliver_poster() -> None:
    home = Path(__file__).resolve().parent
    source = home / "entry.png"
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / source.name)


if __name__ == "__main__":
    deliver_poster()
