import functools

import z3

from aoc import ints

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


INSTRUCTIONS = {}


@functools.cache
def position(seq):
    instruction = INSTRUCTIONS[seq]
    split = instruction.split()
    numbers = ints.extract(instruction)

    coordinates = [0, 0]
    if "between" in split:
        left = split[3]
        right = split[5]

        coordinates[0] = (position(left)[0] + position(right)[0]) // 2
        coordinates[1] = (position(left)[1] + position(right)[1]) // 2

    elif "from" in split:
        x = numbers[0]
        y = numbers[1]

        anchor = split[4]

        coordinates[0] = position(anchor)[0] + x
        coordinates[1] = position(anchor)[1] + y

    elif "at" in split:
        x = numbers[0]
        y = numbers[1]

        coordinates[0] = x
        coordinates[1] = y

    return coordinates


def parse(input):
    for line in input:
        line = line.strip()

        seq = line.split(' ')[0]
        INSTRUCTIONS[seq] = line


def part1(input):
    # A is at 10606,13707
    # B is +17,-161 from A
    # C is -91,+60 from D
    # E is at 10379,13888
    # G is +0,-0 from H
    # SHOVEL is between F and C
    # F is at 9960,13817
    # D is between E and B

    parse(input)
    answer = position("SHOVEL")

    return ','.join([str(val) for val in answer])


COORDINATES = {}


def solve_equations(input, target):
    solver = z3.Solver()

    for instruction in input:
        split = instruction.split()
        seq = split[0]

        x = z3.Real(seq + 'x')
        y = z3.Real(seq + 'y')

        if "at" in instruction:
            numbers = ints.extract(instruction)

            solver.add(x == numbers[0])
            solver.add(y == numbers[1])

        elif "from" in instruction:
            anchor = split[4]
            numbers = ints.extract(instruction)

            ax = z3.Real(anchor + 'x')
            ay = z3.Real(anchor + 'y')

            solver.add(x == ax + numbers[0], y == ay + numbers[1])

        elif "between" in instruction:
            left = split[3]
            right = split[5]

            lx = z3.Real(left + 'x')
            ly = z3.Real(left + 'y')

            rx = z3.Real(right + 'x')
            ry = z3.Real(right + 'y')

            solver.add(2 * x == lx + rx, 2 * y == ly + ry)

    solver.check()
    model = solver.model()

    tx = model[z3.Real(target + 'x')]
    ty = model[z3.Real(target + 'y')]

    assert isinstance(tx, z3.RatNumRef)
    assert isinstance(ty, z3.RatNumRef)

    return ",".join([str(tx.as_long()), str(ty.as_long())])


def part2(input):
    # TODO: Look into writing my own very simple Gaussian elimination?
    answer = solve_equations(input, 'X')

    return answer


if __name__ == "__main__":
    main()
