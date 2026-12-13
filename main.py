import os

LINE = (
    "Mom's beef rendang: simmer coconut milk until it splits and fries "
    "the meat dark in its own oil, then hide the last spoonful from Dad, "
    "who always 'just tastes' half the pot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
