#!/usr/bin/env python3
"""Write the innocent-cat picture to entry.png in the output folder."""

import os
import shutil
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().with_name("entry.png")
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
