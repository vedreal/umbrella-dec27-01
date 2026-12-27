"""Write the umbrella's one-sentence excuse to /output/entry.txt."""
import os

ENTRY = (
    "I flipped inside out to catch the rain before it reached you, and the "
    "puddle sloshing in my canopy proves it worked beautifully for almost "
    "four seconds."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
