import os

ENTRY_TEXT = (
    "Drizzle over a spoonful of burnt garlic oil: the smoky black slick "
    "turns the broth nutty and deep, so every mouthful tastes straight "
    "from a ramen shop."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
