import os

LINE = (
    "At midnight I opened the fridge and found my wife had labeled her "
    "leftovers 'mine' and mine 'ours', which is the most honest marriage "
    "vow either of us has kept."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
