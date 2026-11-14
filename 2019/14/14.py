import collections
from dataclasses import dataclass

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


@dataclass(frozen=True)
class Chemical:
    name: str
    quantity: int


@dataclass(frozen=True)
class Recipe:
    ingredients: tuple[Chemical, ...]
    result: Chemical


ORE = "ORE"
FUEL = "FUEL"


def parse_chemical(text: str) -> Chemical:
    # "7 A" -> Chemical("A", 7); split() also drops surrounding whitespace
    quantity, name = text.split()
    return Chemical(name, int(quantity))


def parse_recipes(input) -> dict[str, Recipe]:
    # result chemical name -> recipe that produces it
    recipes: dict[str, Recipe] = {}

    for line in input:
        components, result = line.split("=>")

        ingredients = tuple(parse_chemical(c) for c in components.split(","))
        recipe = Recipe(ingredients, parse_chemical(result))
        recipes[recipe.result.name] = recipe

    return recipes


def ore_for(recipes: dict[str, Recipe], fuel: int) -> int:
    # chemical name -> amount still to be produced
    needed = collections.defaultdict[str, int](int)
    needed[FUEL] = fuel

    # chemical name -> amount produced by earlier batches but not used yet
    leftover = collections.defaultdict[str, int](int)

    ore_only = False
    while not ore_only:
        ore_only = True

        for chemical in list(needed):
            if chemical != ORE:
                ore_only = False

                needed_amount = needed.pop(chemical)

                used = min(needed_amount, leftover[chemical])
                leftover[chemical] -= used
                needed_amount -= used

                if needed_amount > 0:
                    recipe = recipes[chemical]

                    batches = -(-needed_amount // recipe.result.quantity)
                    produced = batches * recipe.result.quantity

                    leftover[chemical] += produced - needed_amount

                    for ingredient in recipe.ingredients:
                        needed[ingredient.name] += ingredient.quantity * batches

    return needed[ORE]


def part1(input):
    recipes = parse_recipes(input)
    return ore_for(recipes, 1)


ONE_TRILLION = 1_000_000_000_000


def part2(input):
    recipes = parse_recipes(input)

    low = ONE_TRILLION // ore_for(recipes, 1)
    high = low * 2

    assert ore_for(recipes, high) > ONE_TRILLION

    while high - low > 1:
        new = (low + high) // 2

        ore = ore_for(recipes, new)
        if ore > ONE_TRILLION:
            high = new
        else:
            low = new

    return low


if __name__ == "__main__":
    main()
