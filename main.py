#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Writes a 1-1000 character UTF-8 recipe to the make.fun output path.
Deterministic, standard library only, no network.
"""

import argparse
import os
import sys
from pathlib import Path

TITLE = (
    "Mahogany Kitchen Candle (original inspired-by blend)\n"
    "Not a proprietary copy. Public notes: rich mahogany, black "
    "teakwood, dark oak, frosted lavender.\n"
    "Makes one 240 ml amber jar (75 mm wide)."
)

AMOUNTS = (
    "Weigh: 190 g soy-coconut wax + 19 g fragrance (10% load) = 209 g fill.\n"
    "Fragrance split: mahogany/black teakwood 11.4 g (60%), dark oak "
    "4.75 g (25%), frosted lavender 2.85 g (15%).\n"
    "Wick: one CD 18 cotton wick, centered."
)

STEPS = (
    "1. Warm jar. Melt wax in a double boiler to 70\u00b0C (158\u00b0F); "
    "never direct heat.\n"
    "2. Off heat at 60\u00b0C (140\u00b0F), add fragrance, stir slowly "
    "2 minutes.\n"
    "3. Pour at 55\u00b0C (131\u00b0F) in a thin stream; clip wick centered.\n"
    "4. Cool 24 hours undisturbed. Poke 2 relief holes by the wick; "
    "heat-gun top smooth.\n"
    "5. Cure 7 days before burning; scent settles, throw improves.\n"
    "First burn: 2-3 hours to a full melt pool. Trim wick to 6 mm "
    "before each burn."
)

SAFETY = (
    "Safety: heat-proof surface, never leave unattended, away from "
    "drafts/kids/pets; stop at 1.3 cm wax left."
)

RECIPE = "\n".join([TITLE, AMOUNTS, STEPS, SAFETY]) + "\n"


def output_path() -> Path:
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return Path(entry_out)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def write_entry() -> Path:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RECIPE, encoding="utf-8")
    return path


def verify() -> None:
    count = len(RECIPE)
    assert 1 <= count <= 1000, f"recipe is {count} chars, outside 1..1000"
    required = [
        "mahogany",
        "black teakwood",
        "dark oak",
        "frosted lavender",
        "190 g",
        "19 g",
        "11.4 g",
        "4.75 g",
        "2.85 g",
        "CD 18",
        "70\u00b0C",
        "60\u00b0C",
        "55\u00b0C",
        "Cure 7 days",
        "never leave unattended",
        "1.3 cm",
    ]
    lowered = RECIPE.lower()
    for needle in required:
        assert needle.lower() in lowered, f"missing required text: {needle}"
    # Amounts must add up: fragrance split and total fill.
    assert abs((11.4 + 4.75 + 2.85) - 19.0) < 1e-9
    assert 190 + 19 == 209
    assert abs(19 / 190 - 0.10) < 1e-9
    print(f"OK: {count} characters (limit 1000)")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true",
                        help="check length and key recipe details")
    parser.add_argument("--print", action="store_true", dest="print_recipe",
                        help="print the recipe instead of writing it")
    args = parser.parse_args(argv)

    if args.verify:
        verify()
    if args.print_recipe:
        sys.stdout.write(RECIPE)
    if not args.verify and not args.print_recipe:
        path = write_entry()
        print(f"Wrote {len(RECIPE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
