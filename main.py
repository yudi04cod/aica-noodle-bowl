#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (1-1000 chars, UTF-8) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the same recipe, byte for byte, on every run.
Python standard library only.
"""

import os
import sys

RECIPE = (
    "GOLDEN MISO-GINGER BOWL (1 pack instant noodles)\n"
    "BROTH: 1 tsp each white miso, ginger, chilli crisp, vinegar; "
    "1/2 tsp sugar. PROTEIN: 60 g shredded roast chicken. "
    "VEG: 1 spring onion, 30 g spinach, 4 sliced mushrooms. "
    "EGG: 1 large egg. TOPPINGS: 1 tsp sesame seeds, 1 tsp shallots.\n"
    "1. Boil 400 ml water on high; lower in the egg, simmer 6 min, "
    "cool, peel, halve.\n"
    "2. Same water: stir in seasoning, miso, ginger, mushrooms; "
    "boil 1 min.\n"
    "3. Add noodles; cook 2 min medium-high. Add spinach and chicken; "
    "30 sec more.\n"
    "4. Heat off; stir in chilli crisp, vinegar, sugar. "
    "Pour into a bowl.\n"
    "5. Top with the egg, spring onion, sesame and shallots.\n"
    "VARIATIONS: (1) Tom yum: swap miso, ginger for 1 tbsp tom yum "
    "paste, lime; use prawns. (2) Creamy sesame: whisk 1 tbsp tahini "
    "into the broth; add chilli oil.\n"
    "TIPS: (1) Use 400 ml water, less than the packet says, for rich "
    "broth. (2) Cook noodles 30 sec under packet time; they finish in "
    "hot broth. (3) Season off the heat, so vinegar and chilli stay "
    "bright.\n"
)

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = RECIPE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} chars, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    # The gate requires UTF-8 text: prove it encodes cleanly first.
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
