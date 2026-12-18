#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry recipe to entry.txt."""

import os

ENTRY = (
    "Black Opium-inspired perfume, 30.0 g (about 35 ml). Weigh on a 0.1 g "
    "kitchen scale: coffee CO2 extract 1.2 g, vanillin 1.0 g, jasmine "
    "absolute 0.6 g, orange blossom absolute 0.5 g, cedarwood oil 0.6 g, "
    "patchouli oil 0.4 g, pink pepper CO2 0.3 g, pear ester (ethyl "
    "2,4-decadienoate 10% in alcohol) 0.3 g, 96% perfumer's alcohol 25.1 g.\n"
    "Stir vanillin into half the alcohol in a warm bath under 40C (no flame) "
    "until dissolved; cool. Add cedar, patchouli, coffee, then jasmine, "
    "orange blossom, pink pepper, pear; top up with remaining alcohol, cap, "
    "shake 1 minute.\n"
    "Macerate sealed, dark and cool, 14 days, shaking daily week one; rest 7 "
    "more days. Chill overnight, coffee-filter sediment, decant to a spray "
    "bottle. Pear/pink pepper sparkle first, white flowers follow, "
    "coffee-vanilla lasts.\n"
    "Safety: follow the lowest supplier IFRA/usage limit. Patch-test inside "
    "elbow, wait 24 hours; skip if red, itchy or burning. Avoid eyes, broken "
    "skin, flames; keep from children, do not ingest, stop if irritated."
)


def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
