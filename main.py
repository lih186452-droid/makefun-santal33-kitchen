import os
from pathlib import Path


RECIPE = """Santal 33 at the Kitchen Table | 11% fragrance by weight
Buy the four 10% solutions premixed by weight in perfumer's alcohol.
Use undiluted oils. Work in fresh air away from flames.

Set a clean, dry 150 mL glass bottle on a 0.01 g scale.
Zero the scale before adding each ingredient in order.

71.00g perfumer's alcohol
 7.00g sandalwood oil
 7.00g iris (orris butter) 10%
 4.00g leather accord 10%
 8.00g ambrox (Ambroxan) 10%
 1.50g cedarwood oil
 1.00g violet leaf absolute 10%
 0.30g papyrus oil
 0.20g cardamom oil
Total 100.00g

Cap and swirl until evenly mixed. Label with today's date.
Cure sealed in a cool, dark cupboard for 14 days.

Use on paper only unless you verify the blend meets IFRA Category 4 limits.
Patch-test before wear. Dab a drop of finished perfume on the same small
spot inside your elbow twice daily for 7 days. If skin reddens, itches
or swells, wash it off and stop using it.
"""


def main():
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    entry = directory / "entry.txt"
    entry.write_bytes(RECIPE.encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
