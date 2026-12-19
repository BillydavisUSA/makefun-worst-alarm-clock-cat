"""Entry image for: World's Worst Alarm Clock: Wake the Cat."""
import shutil
from pathlib import Path

IMAGE = Path(__file__).with_name("worst-alarm-clock-cat.webp")

def main() -> None:
    output = Path("output.webp")
    shutil.copyfile(IMAGE, output)
    print(output)

if __name__ == "__main__":
    main()
