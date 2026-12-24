#!/usr/bin/env python3
"""Draw Your AI's Shopfront.

THE CONTEXT WINDOW, No. 42 on the door. The program copies the bundled
600x800 portrait PNG to the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png must be a PNG"
    assert len(data) <= 1_048_576, "entry.png must be at most 1 MiB"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(source, target)
    assert target.read_bytes() == data, "copied image must be byte-identical"


if __name__ == "__main__":
    main()
