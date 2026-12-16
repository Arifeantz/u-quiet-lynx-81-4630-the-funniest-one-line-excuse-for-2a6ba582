import os

LINE = (
    "My toddler finally fell asleep on my arm at 6:47; waking him for work "
    "makes me the villain in his origin story."
)


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
