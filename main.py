import os

OUTPUT_PATH = "/output/entry.txt"
LINE = (
    "Six days unopened by the door with your wet swimsuit inside. "
    "Whatever's growing in me is yours now."
)
assert 1 <= len(LINE) <= 160


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
