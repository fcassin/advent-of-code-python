import collections

from aoc import ints

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def part1(input):
    values = []
    for line in input:
        value = ints.extract_one(line)
        values.append(value)

    counter = collections.Counter(values)

    mult = 1
    for element in counter.most_common(3):
        mult = mult * int(element[0])

    return mult


def part2(input):
    values = []
    for line in input:
        value = ints.extract_one(line)
        values.append(value)

    counter = collections.Counter(values)

    mult = 1
    keys = counter.most_common(len(counter.items()))
    least_common = keys[-3:]
    for element in least_common:
        mult = mult * int(element[0])

    return mult


if __name__ == "__main__":
    main()
