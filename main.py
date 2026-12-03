#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — entry.

Writes exactly one recipe to /output/entry.txt (1-1000 UTF-8
characters, not only whitespace), as the sealed scorer's gate
requires. Deterministic, stdlib only, no network, no secrets,
no randomness.

The dish: THE GOLDEN FRIDGE-RAID OATCAKE — a savoury oat-egg
pancake, one pan, 10 minutes, ~40g protein per serving, from
a basic student fridge (eggs, oats, Greek yogurt, cheddar,
frozen spinach).

Protein math (USDA approx, per serving — see BUILD_LOG.md):
  2 large eggs            12.6 g
  40 g rolled oats         5.3 g
  150 g plain Greek yogurt 15.5 g
  30 g cheddar             7.5 g
  60 g frozen spinach      1.7 g
  TOTAL                   42.6 g -> "~40 g" is a conservative,
  honest rounded figure, not an inflated claim.
"""

import os

ENTRY = """THE GOLDEN FRIDGE-RAID OATCAKE — 10 minutes, one pan, ~40g protein

The crispy-edged, cheesy oat pancake your student fridge was hiding: fluffy inside, golden outside, ready before your first lecture.

INGREDIENTS (1 serving)
- 2 large eggs
- 40g rolled oats
- 150g plain Greek yogurt (100g in the batter, 50g to serve)
- 30g grated cheddar
- 60g frozen spinach
- 1 tsp oil, garlic powder, chilli flakes, salt & pepper

METHOD
1. Whisk the eggs, 100g yogurt and oats in a mug; rest 1 minute as the pan heats.
2. Heat the oil in a non-stick pan over medium heat. Add the spinach and cook 1 minute until thawed, then season.
3. Pour in the oat-egg mix, swirl into a thin round, scatter the cheddar on top.
4. Cook 2–3 minutes until the base is golden and the top just sets, then fold in half.
5. Slide onto a plate, dollop with the rest of the yogurt, dust with chilli flakes. Eat hot.

~40g protein per serving. One pan, one mug, zero washing-up dread — café brunch for pennies."""


PROTEIN_G = {  # USDA approx grams of protein per serving of each ingredient
    "2 large eggs": 12.6,
    "40g rolled oats": 5.3,
    "150g plain Greek yogurt": 15.5,
    "30g cheddar": 7.5,
    "60g frozen spinach": 1.7,
}
# The entry claims "~40g": machine-check the claim against the table
# instead of trusting a hand-written number (total 42.6 g, rounded down).
assert 35 <= sum(PROTEIN_G.values()) <= 45, "protein total outside the claimed range"
assert "~40g protein" in ENTRY, "entry must state the checked protein figure"


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to
    # be UTF-8 text of 1 to 1000 characters, not only whitespace.
    # Fail loudly here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry is whitespace-only"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry not UTF-8 clean"
    # The brief requires all four: catchy name, ingredient list with
    # amounts, numbered steps in order, protein per serving.
    assert "OATCAKE" in ENTRY, "entry must carry its catchy name"
    assert "INGREDIENTS" in ENTRY and "METHOD" in ENTRY, "entry must have ingredients + method"
    for n in ("1.", "2.", "3.", "4.", "5."):
        assert f"\n{n} " in ENTRY, f"entry missing numbered step {n}"
    assert "40g protein" in ENTRY, "entry must state protein per serving"
    assert "10 minutes" in ENTRY, "entry must state the 10-minute time"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
