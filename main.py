"""Proud little robot baker: ship the finished picture to the judge.

The artwork (picture.jpg, 1024x1024) lives beside this file in the repo.
Running the entry simply copies those exact bytes to /output/entry.png,
so every grading run shows the identical image — no randomness, no
network, nothing to install.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "picture.jpg"
TARGET = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing artwork: {SOURCE}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
