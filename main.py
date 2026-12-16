#!/usr/bin/env python3
"""Save the Oversalted Soup — writes the rescue plan to /output/entry.txt."""
import os
from pathlib import Path

ENTRY_TEXT = """Ready in about 15 minutes:
1. Boil a kettle. Ladle one-third of the soup (about 1 litre) into a jug; chill it for tomorrow's grains—nothing wasted.
2. Add 750ml hot water, 300g potato in 1cm dice and 200g frozen peas. Simmer 10 minutes, until the potato is tender.
3. Taste. Still harsh? Swap 250ml soup for 250ml hot water and simmer 2 minutes; repeat once if needed.
4. Off the heat, stir in 1 tablespoon lemon juice and 1 tablespoon olive oil. Serve with unsalted bread.
Why: removing salty broth cuts the salt itself; unsalted water and vegetables dilute the rest, while lemon and oil soften its bite."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
