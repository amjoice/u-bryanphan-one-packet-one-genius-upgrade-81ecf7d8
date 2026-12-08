#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

Run:  python3 main.py
Writes: /output/entry.txt (or $ENTRY_OUTPUT when set, for local testing)
Stdlib only. Deterministic: the same sentence every run.
"""

import os
from pathlib import Path

# The entry: one sentence, 160 characters, naming the single upgrade.
# Winner of local sparring: 3 rounds of pairwise judging against the published
# judge brief (8 candidates round 1, 5 refinements round 2, 4 refinements
# round 3 + final measure test). Black-garlic oil (mayu) beat tahini emulsion,
# crispy noodle nest, miso butter, brown butter, yuzu, scallion oil, garlic
# chips and XO sauce: a real ramen-shop finishing oil, fresh to home cooks,
# vivid in colour, aroma, texture and taste.
ENTRY = (
    "Bloom a spoonful of black-garlic oil into the broth until it turns "
    "silky, inky and smoky, its toasted, bitter-sweet char giving the packet "
    "a ramen shop's depth."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text == text.strip() and text, "entry must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
