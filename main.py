"""Taste of Home: One Line, One Trick — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = 'Scallion-oil noodles: fry scallion whites in lard till mahogany and jammy, pour the smoking oil over soy-dark noodles till they hiss — eat at the stove; bowl one never survives the walk to the table.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
