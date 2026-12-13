"""One Yelp-style review by a game character about its player.

Deterministic and standard-library only: the same fixed line, inside
the 199-character gate, is written on every run. The joke is the
classic RPG hoarder — potions saved for a later that never comes.
"""

from pathlib import Path

LINE = (
    "★★☆☆☆ Skipped my death cutscene, hoarded 47 healing potions "
    "'for later,' then died to the tutorial rat, inventory untouched. "
    "Well played, hero: later was the rat. — your knight"
)


def main() -> None:
    """Write the review to the competition output file."""
    assert 1 <= len(LINE) <= 199
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
