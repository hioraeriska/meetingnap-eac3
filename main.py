import os

LINE = (
    "My eyelids unionized at slide 43: two unpaid blinks since 9:06, "
    "so they struck, took my pen hostage, and demand coffee before negotiations."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
