# SPDX-License-Identifier: MIT
"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os

ENTRY = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 180g cold milk, 10g honey (sweetener), 120g ice.
Sift matcha into a bowl, add water at 75°C, and whisk fast in M/W strokes for 20-30 seconds until smooth and foamy.
Fill a glass with ice, milk, and honey; stir. Pour matcha slowly over the ice to layer green on white, then stir to drink.
Tip: Above 80°C matcha turns bitter; at 75°C, 4g to 180g milk stays vivid and bold as the ice melts.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
