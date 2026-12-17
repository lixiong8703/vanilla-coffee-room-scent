# Luxury Vanilla Coffee Room Scent Recipe

[![make.fun](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/c/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/lixiong8703/vanilla-coffee-room-scent/rank.svg)](https://make.fun/c/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/lixiong8703/vanilla-coffee-room-scent/reward.svg)](https://make.fun/c/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

A short English simmer-pot recipe for a vanilla-coffee room scent, made only
from ordinary kitchen ingredients. `main.py` writes the entry text to
`/output/entry.txt`; `recipe.py` holds the text and quantities, `checks.py`
verifies the gate and the arithmetic before anything is written.

## Entry (787 characters, gate limit 800)

```text
Velvet Espresso Vanilla - simmer-pot room scent
Need: 750 ml water; 30 g coffee beans, crushed; 1 vanilla pod (3 g), split; 8 g cacao nibs; 10 g brown sugar; 1 cinnamon stick (5 g); 3 g orange peel, no pith; 2 cloves.
1. Toast coffee + cacao in dry pan, low heat, 2 min, stirring; do not scorch.
2. Add water, sugar, cinnamon, cloves; just boil, then lowest simmer.
3. Add vanilla pod + seeds; simmer 25 min. Orange peel last 5 min only, for lift, not dominance.
4. Top up hot water; keep submerged; simmer up to 2 hours.
Scent: espresso and cacao first, then creamy vanilla, caramel sugar, whisper of spice and orange - a quiet luxury cafe, never bitter or syrupy.
Room scent only: not for skin, do not drink; no flammable solvents. Never leave unattended; keep water above ingredients.
```

## Quantity check

- Weighed dry ingredients: 30 + 3 + 8 + 10 + 5 + 3 = 59 g, plus 2 cloves.
- Water: 750 ml, i.e. about 12.7 ml per gram of dry ingredients — a gentle
  simmer pot, not a concentrated brew.
- Coffee : vanilla = 30 g : 3 g = 10 : 1 by weight; the pod is potent, so
  vanilla creams the coffee instead of turning it syrupy.
- Brown sugar (10 g) only rounds bitterness; cinnamon (5 g) and 2 cloves stay
  a whisper; orange peel (3 g) goes in for the last 5 minutes only.
- Timing: 2 min toast, 25 min simmer after vanilla, orange in the final
  5 min, up to 2 hours total with hot-water top-ups.

## Safety

Room scent only: not for skin, do not drink, no flammable solvents (water
base only, vanilla pod rather than alcohol-based extract). Never leave the
pot unattended; keep the water level above the ingredients.

## Run

```sh
python3 checks.py   # gate + arithmetic self-check
python3 main.py     # writes /output/entry.txt (deterministic, same bytes each run)
```
