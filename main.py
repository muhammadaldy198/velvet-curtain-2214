import os

LINE = "3:14, I hid in your slipper by the door and bit the left big toe that got up for water."


def main():
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
