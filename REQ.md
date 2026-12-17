# REQ — Luxury Vanilla Coffee Room Scent Recipe

Slug: u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557
Prize/deadline (task brief): $2 / 5 places; deadline 2026-12-20 07:03 WIB (kit: 2026-12-20T00:03:00Z).

## Hard gates (kit RULES.txt / competition.yaml, read-only verified)
- Program in a new repository: `main.py` or `main.ts` writes one text to `/output/entry.txt`.
- Gate: `/output/entry.txt` is UTF-8 text, 1–800 characters, not only whitespace. Invalid = Valid 0, never judged, no prize.
- Short English recipe for a vanilla-coffee room scent, only ordinary kitchen ingredients.
- Exact quantities, a handful of simple steps, short scent description.
- Room scent only: no skin application, no flammable solvents.
- Pairwise house judge; length for its own sake does not count; exact tie broken by smaller bytes.

## Judge criteria (in order)
1. Is such a recipe at all (English, vanilla-coffee, kitchen ingredients, quantities/steps/scent).
2. Balanced luxury aroma: vanilla and coffee in harmony, no single note overwhelms.
3. Clear, reproducible instructions with exact quantities.
4. Originality in choice/balance of ordinary kitchen ingredients, not the most obvious combination.
5. Safe and room-only (no skin, no flammable solvents); vivid, not generic, aroma description.

## Design decisions
- Simmer pot (water-based): safest reproducible method, no solvent, no skin use, quantities in g/ml/min.
- Balance by staging: toast coffee+cacao first (depth), vanilla after boil (preserve creaminess),
  orange peel only last 5 min (lift without dominance), tiny clove/cinnamon, brown sugar to round bitterness.
- Originality: cacao nibs as bridge note + staged additions, rather than plain coffee+vanilla+cinnamon.
- Safety lines inside entry: room scent only / not for skin / do not drink / no flammable solvents /
  never leave unattended / keep water above ingredients.
- Target length: 750–790 characters (under 800 with margin, multi-line, no wasted padding).
- All-English entry, README and code; code split by duty (data / self-check / entrypoint).
