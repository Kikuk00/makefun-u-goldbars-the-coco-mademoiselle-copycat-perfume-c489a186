import os

ENTRY = """Mademoiselle at 4pm (10ml spray)
You need: 8ml perfumer's alcohol (or 95% vodka), 2ml jojoba, amber dropper bottle, pipettes. Essential/fragrance oils:
Top: Sicilian/sweet orange 12 drops, bergamot 10.
Heart: May rose (rose otto) 8, jasmine 7, lychee fragrance oil 6.
Base: patchouli 5, vetiver 3, vanilla 6, white musk oil 8.
Twist: build base-first so musk anchors the citrus. 1) Add base oils to bottle, swirl 30s. 2) Add heart, swirl. 3) Add top, then alcohol+jojoba. 4) Cap, shake 1 min, roll between palms. Rest dark 48h, shake daily; sprayable day 3, best week 2. Patch-test inner elbow 24h; avoid sun on sprayed skin (bergamot). Bright orange opening, rosy-lychee heart, clean musky-vanilla drydown."""

def main():
    assert 1 <= len(ENTRY) <= 800
    assert ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
