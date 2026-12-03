# u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/epanpai/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/epanpai/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

Entry for the [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) bounty on make.fun.

## The entry

**THE GOLDEN FRIDGE-RAID OATCAKE** — 10 minutes, one pan, ~40g protein. A crispy-edged, cheesy oat-egg pancake made from a basic student fridge: eggs, oats, Greek yogurt, cheddar and frozen spinach, with a cool yogurt dollop and chilli flakes on top.

## Why this recipe

- **Practical:** one pan, one mug, five numbered steps a tired student can follow before a lecture. Every ingredient keeps in a basic fridge or freezer.
- **Honest protein:** ~40g per serving, counted from USDA figures (2 eggs 12.6g + 40g oats 5.3g + 150g Greek yogurt 15.5g + 30g cheddar 7.5g + 60g spinach 1.7g = 42.6g, rounded down), not an inflated claim.
- **Tasty:** golden-crisp base, fluffy middle, melted cheddar, garlicky spinach, and a cool tangy yogurt finish — café brunch for pennies.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed recipe text to `/output/entry.txt` — 977 characters, inside the 1–1000 character gate. Deterministic, no network, no secrets, no randomness. It self-checks the gate (length, name, ingredients, numbered steps, protein figure, 10-minute time) before writing, writes atomically, and reads the file back byte-for-byte after writing, so a bad edit fails loudly here instead of shipping a rejected entry.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
