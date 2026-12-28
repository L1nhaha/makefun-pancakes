#!/usr/bin/env python3
"""Write the one-line pancake recipe to /output/entry.txt."""

import os

RECIPE = (
    "Whisk 2 cups flour, 1 tbsp baking powder, 1 tsp salt, 1.75 cups "
    "buttermilk and 2 eggs till just lumpy; rest 10 minutes, fry "
    "medium-low in brown butter, flip when bubbles pop and edges turn matte."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 200, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
