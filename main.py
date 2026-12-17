#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt.

An output path may be given as the first argument or via ENTRY_OUTPUT,
which makes local testing possible without touching /output.
"""

import os
import sys
from pathlib import Path

ENTRY = """MIDNIGHT CHILI-PEANUT SPAGHETTI - serves 1, 12 min, 1 pan
Glossy, spicy, salty-sweet cupboard noodles. No shop trip.

Ingredients
90 g dried spaghetti; 80 g frozen peas; 1 egg; 1/2 tsp salt
Sauce: 2 tbsp (32 g) peanut butter, 1 tbsp soy sauce, 2 tsp rice vinegar, 2 tsp chili crisp (or 1 tsp sriracha), 1 tsp sugar, 1 small grated garlic clove, 1 tsp sesame oil

Method
1. Boil 1 L water + salt. Add spaghetti, stir 1 min, cook packet time minus 1 min.
2. With 6.5 min left, lower in egg in shell; with 2 min left, add peas (jammy yolk).
3. Meanwhile whisk sauce in your eating bowl. Stiff is right.
4. Whisk in 75 ml hot pasta water in 3 additions, until pourable like double cream.
5. Drain, tip into bowl, toss 30 sec until glossy. Cool egg 20 sec under tap, peel, halve on top.
No peas? Swap 80 g frozen corn or drained chickpeas.

Pro tip: Scoop pasta water out before draining; its starch makes the sauce silky and clingy, not pooled.
"""


def main() -> None:
    output = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
