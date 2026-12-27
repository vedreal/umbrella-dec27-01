"""Write the umbrella's one-sentence excuse to /output/entry.txt."""
import os

ENTRY = (
    "I flipped inside out to catch the rain before it reached you, and the "
    "puddle sloshing in my canopy proves it worked beautifully for almost "
    "four seconds."
)


def main() -> None:
    # Reviser gate re-check: exactly one sentence, within the 200-char cap,
    # no title/list/newline that could read as a second sentence.
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
