from pathlib import Path
import os

RECIPE = """Original J'adore-note-inspired eau de parfum, 30 g (not the proprietary formula). Use cosmetic-grade perfumery materials and a 0.01 g scale; every amount below is in grams. In a clean glass vial, weigh and gently mix in order:
Base (2.30 g): musk 0.90, vanilla 0.65, cedar 0.45, blackberry 0.30.
Heart (1.80 g): jasmine 0.35, lily-of-the-valley 0.20, tuberose 0.15, freesia 0.25, rose 0.30, orchid 0.20, plum 0.20, violet 0.15.
Top (1.10 g): pear 0.25, melon 0.15, magnolia 0.20, peach 0.20, mandarin 0.15, bergamot 0.15.
Add 24.80 g perfumer's alcohol to the 5.20 g concentrate; stir, cap, and macerate 2–4 weeks in a cool, dark place, gently shaking weekly. Patch-test a drop diluted in carrier oil; stop use if irritation occurs."""


def main():
    if len(RECIPE) > 900:
        raise ValueError(f"Recipe exceeds the 900-character limit: {len(RECIPE)}")
    output_path = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    output_dir = Path(output_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
