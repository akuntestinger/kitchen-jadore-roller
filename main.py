#!/usr/bin/env python3
"""Kitchen J'adore-Inspired Roller: a beginner DIY perfume recipe.

Writes the recipe (878 characters, under the 900-character gate) to
entry.txt in $MAKEFUN_OUTPUT_DIR when set, else /output/entry.txt.
The blend is an original inspired-by recipe built from J'adore's public
notes, using ordinary soap/candle fragrance oils a beginner can buy,
weighted so jasmine and lily lead over a soft musk-vanilla base.
"""
import os

RECIPE = """Kitchen J'adore-Inspired Roller (10 ml)
My own blend from its public notes, using ordinary soap/candle fragrance oils, not costly absolutes. Count slowly; one extra drop won't ruin it.
Base: musk 2 drops, vanilla 1, cedar 1, blackberry 1.
Heart: jasmine 3, lily-of-the-valley 2, tuberose 1, freesia 1, rose 1, orchid 1, plum 1, violet 1.
Top: pear 2, melon 1, magnolia 2, peach 1, mandarin 1, bergamot 2.
Plus 8 g fractionated coconut oil (25 scent drops total).
Put the base drops in the roller bottle first and swirl, then add the heart, then the top. Top up with carrier oil, cap, roll between your palms for 30 seconds, and label it with today's date. Rest 7 days in a dark cupboard, rolling once daily; the pear-melon sparkle settles into jasmine-lily over soft musk-vanilla.
Patch-test one swipe inside your elbow and wait 24 hours; skip it if your skin itches or reddens."""


def main():
    # The gate is 1-900 UTF-8 characters; fail loudly here rather than
    # ship an entry the scorer would mark invalid.
    assert 1 <= len(RECIPE) <= 900, len(RECIPE)
    # Every layer must be named, or the recipe reads as a checklist
    # with a missing stage rather than a wearable blend.
    for layer in ("Base:", "Heart:", "Top:", "Patch-test"):
        assert layer in RECIPE, layer
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
