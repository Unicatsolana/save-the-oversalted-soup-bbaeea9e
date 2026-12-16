#!/usr/bin/env python3
"""Save the Oversalted Soup — writes the rescue plan to /output/entry.txt."""
import os
from pathlib import Path

ENTRY_TEXT = """Ready in 15 minutes:
1. Boil kettle. Ladle one-third soup (1 litre) into jug; chill for tomorrow's grains—nothing wasted.
2. Add 750ml hot water, 300g potato in 1cm dice, 200g frozen peas. Simmer 10 minutes until potato tender.
3. Taste. Still harsh? Swap 250ml soup for 250ml hot water, simmer 2 minutes; repeat once if needed.
4. Off heat, stir in 1 tbsp lemon juice, 1 tbsp olive oil. Serve with unsalted bread.
Why: removing salty broth cuts salt; unsalted water and vegetables dilute rest, while lemon and oil soften bite."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
