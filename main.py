import os

LINE = (
    "In our defense, we were waiting on the kitchen counter for the spare "
    "you promised to cut in March, and when the door clicked shut we "
    "assumed the meeting had finally started without you."
)

assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
