"""Fridge Raid Breakfast entry: one deterministic student recipe.

Writes a single complete recipe to $OUT_DIR/entry.txt (UTF-8, one trailing
newline). Standard library only, no external assets.
"""

import os

RECIPE = """Golden Oat Panic Pan

10-min high-protein breakfast from a basic fridge: eggs, oats, yogurt, bread, frozen veg.
Serves 1. Total 10 min.

Ingredients:
- 2 eggs (100g)
- 30g porridge oats
- 60g frozen spinach
- 30g cheddar, grated
- 1 slice wholemeal bread (35g)
- 2 tbsp Greek yogurt (30g)
- 1 tsp oil (5ml)
- 1/4 tsp salt
- 1/4 tsp black pepper, divided
- 1/4 tsp chilli flakes

1. (0-1 min) Beat eggs, 30g oats, 1/4 tsp salt, 1/8 tsp pepper.
2. (1-3 min) Heat 1 tsp oil in non-stick pan on medium. Add 60g spinach + 2 tbsp water; cover 2 min until wilted, then dry off.
3. (3-6 min) Pour in mix. Stir 2 min until softly set; rest 1 min for golden edges.
4. (6-7 min) Fold in 30g cheddar; remove from heat while glossy.
5. (7-9 min) Toast bread in same pan 1 min/side; pile on scramble.
6. (9-10 min) Top with 2 tbsp yogurt, 1/4 tsp chilli flakes, 1/8 tsp pepper. Eat hot.

Protein: ~32g per serving"""


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
