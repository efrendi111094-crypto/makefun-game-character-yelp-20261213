"""Write one Yelp-style review by a game character about its player."""

from pathlib import Path

LINE = (
    "★★☆☆☆ Skipped my death cutscene, saved 47 healing potions "
    "'for later,' then died to the tutorial rat at full inventory. "
    "Congrats, hero: later was the rat. — your knight"
)


def main() -> None:
    """Write the review to the competition output file."""
    assert 1 <= len(LINE) <= 199
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
