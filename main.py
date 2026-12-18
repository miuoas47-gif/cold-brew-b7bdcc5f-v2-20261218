#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to entry.txt.

Formula design (all weights, so a kitchen scale repeats it exactly):
120 g coffee to 720 g water is a true 1:6 concentrate; serving 60 g of
it with 120 g water/ice is a 1:2 dilution, landing near a balanced
1:18 final cup. Sixteen hours at 20C with a coarse sea-salt grind
extracts sweetness without the harsh fines that squeezing forces out.
"""
import os

ENTRY = (
    "120g medium-dark coffee, coarse sea-salt grind +720g water "
    "(1:6) in jar; stir, steep 16h at 20C. Paper-filter; "
    "never squeeze grounds (bitter fines). Serve 60g+120g water/ice (1:2)."
)


def main() -> None:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
