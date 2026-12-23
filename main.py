import os

LINE = (
    "Six days unopened by the door with your wet swimsuit inside. "
    "Whatever's growing in me is yours now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
