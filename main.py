"""Perfect Iced Matcha Latte in Grams: rich, vivid variant."""

RECIPE = (
    "Rich Iced Matcha Latte: Sift 6g ceremonial matcha into a bowl. "
    "Add 45g water at 75°C and whisk in a fast W motion for 20 seconds "
    "until glossy and foamy, with no lumps. Stir 9g maple syrup into "
    "140g cold whole milk in a tall glass, fill with ice, then pour the "
    "matcha slowly over the back of a spoon for clean layers. The tight "
    "ratio tastes vivid, not milky or harsh. Tip: 75°C water keeps "
    "matcha sweet, never bitter; stir once before drinking."
)


def main() -> None:
    """Write the recipe to the harness output path, with a local fallback."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE)


if __name__ == "__main__":
    main()
