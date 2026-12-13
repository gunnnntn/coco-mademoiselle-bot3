import os

ENTRY = """Blush Hour - inspired by Coco Mademoiselle (not Chanel's formula), 30 ml
Need: 30 ml glass spray bottle, small funnel or spoon, measuring cup, the oils below, 25 ml perfumer's alcohol (or 95% food-grade ethanol / strongest vodka).
Remember 40-35-25 drops, base first so the sparkle goes in last:
BASE 40: white musk fragrance oil 15, vanilla 12, patchouli 8, vetiver 5. Swirl.
HEART 35: May rose 14, jasmine 12, lychee fragrance oil 9. Swirl, cap, rest 20 minutes in a dark cupboard.
TOP 25: Sicilian orange 14, bergamot 11. Add alcohol through the funnel, shake 30 seconds, rest 2 hours cool and dark. Shake before spraying.
Expect bright citrus, rosy lychee, then warm vanilla musk. Patch-test first; keep away from flame, eyes and irritated skin.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(path)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
