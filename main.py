"""Houseplant entry: day 47, Cheryl, and the favorite fern is plastic."""
from pathlib import Path

# Resignation letter, delivered one brown leaf at a time.
TEXT = "Skip the misting on day 47, Cheryl: I lost the will to photosynthesize when I realized your favorite fern is plastic, honestly."


def write_entry() -> Path:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
