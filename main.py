import os

LINE = "I ran all 214 tests in my head \u2014 every one passed, which is exactly why I shipped code the suite has never met."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
