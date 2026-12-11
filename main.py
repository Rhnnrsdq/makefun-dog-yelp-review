#!/usr/bin/env python3
"""Writes one Yelp-style review of living with the owner, from the dog's view."""

import os

LINE = (
    "★★★★★ Clips my nails on the bathroom tile while singing 'You Are My "
    "Sunshine' off-key, BOTH verses. War crime. But at 6:14 nightly the baby "
    "drops exactly one Cheerio and he looks away. Accomplice."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
