from pathlib import Path

ENTRY_TEXT = (
    "Drizzle over a spoonful of burnt garlic oil: the smoky black slick "
    "turns the broth nutty and deep, so every mouthful tastes straight "
    "from a ramen shop."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 180


def check_gate(text):
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit("entry text must be 1 to 180 characters")


def main():
    check_gate(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
