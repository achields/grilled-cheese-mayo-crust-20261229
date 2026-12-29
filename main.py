#!/usr/bin/env python3
"""The grilled cheese, written so a stranger can cook it.

Half-inch sourdough, American for the melt and grated sharp cheddar
for the bite, mayonnaise instead of butter on both crusts, and a lid
on the pan at medium-low, four minutes a side. Every choice the
judge asks for is in the line, and the covered pan is the trick that
makes the centre molten before the crust goes too far. 199 of the
200 characters allowed, nothing wasted on a title or a list.
"""

import os
import sys

RECIPE = (
    "Spread 1 teaspoon mayonnaise on each crust of two 1/2-inch "
    "sourdough slices, fill with 1 slice American and 1 ounce grated "
    "sharp cheddar, and cook covered on medium-low 4 minutes a side "
    "until molten."
)
CAP = 200


def check(text):
    if "\n" in text or "\r" in text:
        return "the recipe spilled past one line"
    if text != text.strip() or not text:
        return "the recipe is empty or padded"
    if len(text) > CAP:
        return "recipe is %d chars, cap is %d" % (len(text), CAP)
    for needed in ("sourdough", "American", "cheddar", "mayonnaise", "covered"):
        if needed not in text:
            return "the recipe lost its " + needed
    return None


def main():
    fault = check(RECIPE)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(RECIPE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != RECIPE:
            print("entry.txt does not read back as the recipe", file=sys.stderr)
            return 1
    print("grilled cheese, covered and molten: %d chars" % len(RECIPE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
