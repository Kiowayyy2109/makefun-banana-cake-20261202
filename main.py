"""One pound, one perfect banana cake — make.fun entry.

One complete classic banana cake recipe (1-1000 characters) built on one
pound each of flour, butter, sugar, eggs and very ripe bananas, every
amount repeated in grams, with steps, times, temperatures, two
variations and three fail-proof tips.
"""

import os

ENTRY = (
    "ONE-POUND BANANA CAKE\n"
    "454g flour, 454g butter, 454g sugar, 454g eggs (about 8), 454g very ripe "
    "bananas, mashed; 2 tsp baking soda, 1 tsp salt, 2 tsp vanilla.\n"
    "1. Heat oven to 175C/350F. Grease and line a 23cm tin.\n"
    "2. Cream butter and sugar 5 min until pale. Beat in eggs one by one, then "
    "vanilla and banana.\n"
    "3. Fold in flour, soda and salt until just combined; do not overmix.\n"
    "4. Bake 55-65 min until a skewer comes out clean. Cool 15 min in the tin, "
    "then turn out.\n"
    "Variations: (1) fold in 100g dark chocolate chips; (2) swirl 3 tbsp "
    "peanut butter over the top before baking.\n"
    "Tips: (1) bananas must be black-spotted - that is where the flavour "
    "lives; (2) room-temperature butter and eggs give an even rise; (3) if the "
    "top browns early, tent with foil so the crumb stays moist."
)
MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
