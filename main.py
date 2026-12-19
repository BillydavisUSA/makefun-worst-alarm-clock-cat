"""World's Worst Alarm Clock: Wake the Cat.

Entry for the make.fun one-image bounty. The artwork lives next to
this file as worst-alarm-clock-cat.webp.
"""

import shutil
from pathlib import Path

IMAGE = Path(__file__).with_name("worst-alarm-clock-cat.webp")
ENTRY_PNG = Path(__file__).with_name("entry.png")
OUTPUT = Path("/output/entry.png")


def describe() -> str:
    size_kb = IMAGE.stat().st_size / 1024
    return f"Artwork: {IMAGE.name} ({size_kb:.1f} KB)"


def write_output() -> Path:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ENTRY_PNG, OUTPUT)
    return OUTPUT


def main() -> None:
    print("World's Worst Alarm Clock: Wake the Cat")
    print(describe())
    print("The cat, predictably, is still asleep.")
    print(f"Wrote {write_output()}")


if __name__ == "__main__":
    main()
