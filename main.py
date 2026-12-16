import os

LINE = (
    "You left me one sheet, no toner, and a 90-page deck. "
    "I chose the only honest error message: me, sideways."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
