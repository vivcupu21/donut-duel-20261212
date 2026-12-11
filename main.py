#!/usr/bin/env python3
"""Write the Donut Duel recipe entry to the output directory."""
import os
from pathlib import Path

RECIPE = """Brown-Butter Vanilla Donuts (12)
DOUGH: 420g bread flour, 50g sugar, 7g instant yeast, 6g fine salt, 1/2 tsp nutmeg, 180ml warm milk (38C), 2 eggs (100g, room temp), 60g butter browned+cooled, 1 tsp vanilla.
1. Whisk dry ingredients. Add milk, eggs, vanilla; mix 2 min to shaggy dough. Rest 10 min.
2. Knead 6-8 min, drizzling in brown butter, until smooth, elastic, slightly sticky. Cover; rise 60-75 min at 24-26C, until doubled.
3. Roll on floured surface 1.2cm thick. Cut 8cm rounds, 3cm holes; reroll scraps once. On floured parchment, cover, proof 30-40 min until puffy; fingertip dent springs back slowly.
4. Heat 1.5L neutral oil to 175C in a heavy pot (thermometer!). Fry 3 at a time 60-75 sec/side, deep golden, holding 170-180C. Drain on rack 2 min. Fry holes 30 sec total.
GLAZE: whisk 200g icing sugar, 45ml milk, 15g melted brown butter, 1 tsp vanilla, pinch salt to honey-like pour. Dip warm tops, twist, lift; set 10 min. Pillowy, nutty, vanilla-sweet; eat within 4 hours.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
