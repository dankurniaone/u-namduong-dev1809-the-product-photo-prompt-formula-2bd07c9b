#!/usr/bin/env python3
"""Product photo prompt formula, round 3: evidence, not adjectives."""
import os

ENTRY = (
    "DELETE THE ADJECTIVES. KEEP THE EVIDENCE. "
    "Copy this: '[exact product + color/material], [one honest detail: "
    "fingerprint on glass, crease in leather], on [real "
    "surface, show its edge], lit by [named source] from the [left/right] at "
    "[time], camera at [product height], [coin/hand/doorframe] beside it for "
    "scale, background one shade darker than the product, 4:5, no text, no "
    "floating, no CGI sheen.' "
    "Example: 'matte black earbuds, one bud out of its case, scratched "
    "pins, on wet slate, window light from the left at 7am, coin "
    "beside the case, charcoal background, 4:5, no text, no floating.' "
    "Test before you generate: strike every adjective. If a picture "
    "survives, generate. If only praise survives, rewrite. Models can't "
    "photograph 'premium.' They can photograph 7am."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
