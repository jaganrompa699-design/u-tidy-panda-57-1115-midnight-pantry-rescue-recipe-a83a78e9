"""Write the midnight pantry recipe card entry to /output/entry.txt.

Revision: the draft ran 1224 characters, over the 1000 cap. Cut to the
600-950 card range while keeping exact ratios, heat, timing, pro tip.
"""

import os

ENTRY = """MIDNIGHT PEANUT-CHILI PANTRY NOODLES — serves 1, 10 min
100 g spaghetti or dry noodles, 25 g peanut butter, 15 g soy sauce, 10 g rice vinegar or lime, 8 g sugar, 10 g chili crisp (or 2 g flakes in 10 g oil), 1 grated garlic clove or 2 g powder, 80 g frozen peas, 2 g sesame if handy.
Ratio: peanut : soy : vinegar : sugar = 5 : 3 : 2 : 1.6 by weight.

1. Boil noodles in salted water 1 minute shy of packet time; peas in for the last 60 seconds. Save 80 g pasta water, drain.
2. In the warm pot whisk peanut butter, soy, vinegar, sugar, chili and garlic with 40 g pasta water until pourable.
3. Return noodles and peas; toss on low heat 60-90 seconds, adding pasta water a spoon at a time until glossy and clinging. More vinegar for brightness, more sugar if chili bites.
4. Bowl, sesame on top, eat now.

Pro tip: add pasta water gradually — its starch emulsifies peanut fat into sauce, not oil. Stop slightly loose; it tightens cooling.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
