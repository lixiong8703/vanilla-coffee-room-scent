"""Self-checks: gate limits, required content, quantity self-consistency."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from recipe import DRY_GRAMS, ENTRY, WATER_ML

MAX_CHARS = 800  # kit gate: 1-800 characters


def run_checks() -> dict:
    text = ENTRY
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable
    assert "\n" in text, "entry must be multi-line"
    low = text.lower()
    for needle in (
        "vanilla", "coffee", "750 ml", "30 g", "room scent only",
        "not for skin", "no flammable solvents", "never leave unattended",
        "scent:",
    ):
        assert needle in low, f"missing: {needle}"
    # Quantity arithmetic: weighed dry total and water ratio stay sane.
    dry_total = sum(DRY_GRAMS.values())
    assert dry_total == 59, dry_total
    assert WATER_ML == 750
    assert 10 <= WATER_ML / dry_total <= 15  # ~12.7 ml per gram, a gentle simmer pot
    # Coffee:vanilla 10:1 by weight; spice and sugar stay minor notes.
    assert DRY_GRAMS["coffee beans"] == 10 * DRY_GRAMS["vanilla pod"]
    assert DRY_GRAMS["brown sugar"] < DRY_GRAMS["coffee beans"]
    return {"chars": len(text), "bytes": len(text.encode("utf-8")),
            "dry_grams": dry_total, "water_ml": WATER_ML}


if __name__ == "__main__":
    print(run_checks())
