"""One-line recipe for the perfect pancakes.

Prints a single-sentence pancake recipe and writes it to
/output/entry.txt. Standard library only, no network, deterministic.
"""

LINE = (
    "Whisk 180g flour, 2 tsp baking powder, ½ tsp soda, 25g sugar, "
    "½ tsp salt; add 240ml buttermilk, yolk, 30g brown butter, "
    "rest 10 min, fold stiff egg white, fry 175°C, "
    "flip when bubbles stay open."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
