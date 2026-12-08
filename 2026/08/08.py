import functools
from bisect import bisect_left

from aoc import ints

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def expand(seed, iteration):
    start = iteration - 1
    to_revert = seed[start:start + iteration]
    reverted = reversed(to_revert)
    return seed + ''.join(reverted)


@functools.cache
def build(seed, start, length):
    iteration = 1
    while len(seed) <= start + length:
        seed = expand(seed, iteration)
        iteration = iteration + 1

    return seed


def part1(input):
    seed = None
    start = None
    length = None

    for line in input:
        line = line.strip()

        if seed is None:
            seed = line.split(" ")[1]
        elif start is None:
            start = ints.extract_one(line)
        elif length is None:
            length = ints.extract_one(line)

    assert isinstance(seed, str)
    assert isinstance(start, int)
    assert isinstance(length, int)

    seed = build(seed, start, length)
    return seed[start - 1:start + length - 1]


OFFSET = 100000000000000
SEED = None


def descend(index):
    assert isinstance(SEED, str)

    step = bisect_left(range(OFFSET), index + 1, key=seed_length)

    if step == 0:
        # print(len(SEED), index)
        return SEED[index]

    length = seed_length(step)
    start = length - step

    diff = index - start
    pos = (step - 1) + (step - diff - 1)

    return descend(pos)


@functools.cache
def seed_length(iteration):
    assert isinstance(SEED, str)
    return len(SEED) + (iteration * (iteration + 1)) // 2


def part2(input):
    global SEED

    start = None
    length = None

    for line in input:
        line = line.strip()

        if SEED is None:
            SEED = line.split(" ")[1]
        elif start is None:
            start = ints.extract_one(line)
        elif length is None:
            length = ints.extract_one(line)

    assert isinstance(SEED, str)
    assert isinstance(start, int)
    assert isinstance(length, int)

    buffer = ""
    start = start + OFFSET
    for i in range(start, start + length):
        # descend is 0-based
        buffer = buffer + descend(i - 1)

    return buffer


if __name__ == "__main__":
    main()
