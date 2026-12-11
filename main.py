#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe, written to /output/entry.txt.

Stdlib only, deterministic, no network. The recipe is an original
inspired-by formula (not Dior's commercial formula) built from the
public notes of Dior Sauvage: bergamot on top; Sichuan pepper,
lavender and star anise in the heart; ambroxan and vanilla at the
base. Every material is weighed in grams, the concentrate rests
21 days, and dilution sets a final 18% w/w EDP.

Gate self-check (mirrors the sealed scorer): the text must be
UTF-8, 1 to 1000 characters, and not only whitespace. The program
refuses to write anything that fails the gate.
"""

import os
import sys

RECIPE = (
    "SAUVAGE AT HOME \u2014 18% EDP w/w, 30.00 g, 6 notes "
    "(inspired-by, not Dior's formula)\n"
    "CONCENTRATE 5.40 g \u2014 weigh on a 0.01 g scale; "
    "EO = essential oil:\n"
    "Base: ambroxan crystals 0.86 g (16%), "
    "vanilla absolute 0.27 g (5%)\n"
    "Heart: lavender EO 1.08 g (20%), Sichuan pepper EO 0.38 g (7%), "
    "star anise EO 0.11 g (2%)\n"
    "Top: bergamot FCF EO 2.70 g (50%)\n"
    "MIX: dissolve ambroxan in 10.00 g perfumer's alcohol (95%) at room "
    "temperature until clear; add the other oils base, then heart, "
    "then top; swirl 1 min.\n"
    "REST: 21 days in a cool dark cupboard; shake every 3 days.\n"
    "DILUTE: add perfumer's alcohol to 30.00 g total = 18% w/w EDP; "
    "rest 7 days; filter if cloudy; bottle in amber glass.\n"
    "USE: swirl before spraying; scent matures over 2 weeks.\n"
    "SAFETY: check each supplier's IFRA Category 4 limit at this "
    "dilution; patch-test finished perfume 24 h on inner forearm "
    "first. Alcohol is flammable \u2014 no flame, ventilate well. "
    "FCF bergamot lowers phototoxicity risk. Keep from children; "
    "store cool and dark.\n"
)

MIN_CHARS = 1
MAX_CHARS = 1000


def check_gate(text):
    """Return an error string, or None when the text passes the gate."""
    if not text or not text.strip():
        return "entry is empty or whitespace only"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry is %d chars, gate needs %d-%d" % (
            len(text), MIN_CHARS, MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not UTF-8: %s" % exc
    return None


def main():
    error = check_gate(RECIPE)
    if error is not None:
        print("gate FAIL: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    print("wrote %s (%d chars, %d bytes)"
          % (out_path, len(RECIPE), len(RECIPE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
