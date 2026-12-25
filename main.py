# SPDX-License-Identifier: MIT
import os
from pathlib import Path

TEXT = "It's 3 p.m., I'm empty, and the pens are circling. Refill me now, before I join the stationery!"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

# Revision: Before I Join the Stationery — empty mug refill text entry.
