import os

LINE = (
    "I opened the fridge at midnight for a glass of water and somehow "
    "ended up eating shredded cheese over the sink, like a raccoon who "
    "pays rent and still steals from himself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
