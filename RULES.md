# RULES — compliance trace

Competition: u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557
(Luxury Vanilla Coffee Room Scent Recipe), kit read read-only; no extra kit
instructions were executed.

| Requirement (kit) | How this repo meets it |
|---|---|
| Program in new repo, `main.py`/`main.ts` writes `/output/entry.txt` | `main.py` writes exactly that path |
| Gate: UTF-8, 1–800 characters, not only whitespace | Entry is 787 ASCII characters, multi-line; `checks.py` asserts limit |
| Short English recipe, vanilla-coffee room scent | Title + scent line; all-English entry/README/code |
| Only ordinary kitchen ingredients | Water, coffee beans, vanilla pod, cacao nibs, brown sugar, cinnamon, orange peel, cloves |
| Exact quantities | g / ml / count for every ingredient; minutes for every stage |
| Handful of simple steps | 4 numbered steps |
| Short scent description | Layered scent line (espresso/cacao, vanilla/caramel, spice/orange) |
| Room scent only, no skin application | "Room scent only: not for skin, do not drink" in entry |
| No flammable solvents | Water simmer pot; vanilla pod, no alcohol-based extract |
| Balanced luxury aroma (judge) | 10:1 coffee:vanilla, staged additions, minor spice/sugar, late orange |
| Originality (judge) | Toasted cacao-nib bridge note + staged timing (see CANDIDATES.md) |
| Reproducible (judge) | Exact weights, water volume, heat cues, timings, top-up rule |
| Safety (judge) | Never leave unattended; keep water above ingredients |
| Deterministic output | Two runs produce identical bytes (sha256 verified at build) |
| Code split by duty | `recipe.py` (data), `checks.py` (self-check), `main.py` (entrypoint) |
