TARGET = "input.txt"

ORDER = "roygbv"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def walk(input):
    acc = 0
    current = "r"
    for line in input:
        line = line.strip()

        for char in line:
            start = ORDER.index(current)
            end = ORDER.index(char)

            if end <= start:
                end = end + 6

            diff = end - start
            acc = acc + diff

            current = char

    return acc


def part1(input):
    return walk(input)


def reorder(input):
    input = input.strip()

    new_input = ""
    mapped = {}

    for char in ORDER:
        mapped[char] = 0

    for char in input:
        mapped[char] = mapped[char] + 1

    current = "r"
    while len(input) > 0:
        char = "0"
        target = 6
        for distance in range(5):
            distance = 6 - distance
            target = (ORDER.index(current) + distance) % 6
            char = ORDER[target]

            if mapped[char] != 0:
                break

        new_input = new_input + char * mapped[char]

        current = char
        mapped[current] = 0
        input = input.replace(current, "")

    return new_input


def part2(input):
    result = 0
    for line in input:
        result = walk(reorder(line))
    return result


if __name__ == "__main__":
    main()
