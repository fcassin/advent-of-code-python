TARGET = "input.txt"
COLORS = "roygbv"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def patterns(string, length):
    pattern = string[: length + 1]

    if "?" not in pattern:
        return [pattern]

    ps = []
    for color in COLORS:
        new_pattern = pattern.replace("?", color, 1)
        ps = ps + patterns(new_pattern, length)

    return ps


def expand(line, pattern):
    while len(pattern) < len(line):
        pattern = pattern + pattern

    return pattern[: len(line)]


def match(line, pattern):
    for index, char in enumerate(line):
        if char != "?" and char != pattern[index]:
            return False

    return True


def shortest_period(line):
    for i in range(len(line)):
        for p in patterns(line, i):
            if match(line, expand(line, p)):
                return len(p)

    return len(line)


def part1(input):
    acc = 0

    for line in input:
        line = line.strip()

        acc = acc + shortest_period(line)

    return acc


def has_period(line, length):
    """Finds if the pattern repeats itself in the line by superposing chunks"""
    chunks = []

    for index in range(0, len(line), length):
        chunks.append(line[index : index + length])

    for index in range(length):
        value = ""
        for chunk in chunks:
            if index < len(chunk) and chunk[index] != "?":
                if value == "":
                    value = chunk[index]
                elif chunk[index] != value:
                    return False

    return True


def part2(input):
    very_long = ""

    for line in input:
        line = line.strip()
        very_long = very_long + line

    for size in range(1, len(very_long) + 1):
        if has_period(very_long, size):
            return size

    return len(very_long)


if __name__ == "__main__":
    main()
