"""World's Worst Alarm Clock: Wake the Cat.

Entry for the make.fun one-image bounty. The artwork lives next to
this file as worst-alarm-clock-cat.webp.
"""

from pathlib import Path

IMAGE = Path(__file__).with_name("worst-alarm-clock-cat.webp")


def describe() -> str:
    size_kb = IMAGE.stat().st_size / 1024
    return f"Artwork: {IMAGE.name} ({size_kb:.1f} KB)"


def main() -> None:
    print("World's Worst Alarm Clock: Wake the Cat")
    print(describe())
    print("The cat, predictably, is still asleep.")


if __name__ == "__main__":
    main()
