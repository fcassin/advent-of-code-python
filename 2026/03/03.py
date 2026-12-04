import collections
import functools
import hashlib
import itertools
import math

from aoc import graph, grid, intcode, ints, letter, screen
from dataclasses import dataclass

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def is_square(forest, x, y, size):
    if not tree(forest, x + size, y):
        return False

    if not tree(forest, x, y + size):
        return False

    return tree(forest, x + size, y + size)


def part1(input):
    forest = grid.parse(input)

    count = 0
    for x, col in enumerate(forest):
        for y in range(len(col)):
            if tree(forest, x, y):
                for size in range(1, len(forest)):
                    if is_square(forest, x, y, size):
                        count = count + 1

    return count


def tree(forest, x, y):
    if not grid.inside(forest, x, y):
        return False

    return forest[x][y] == "#"


def is_diamond(forest, x, y, size, dx):
    dy = size - dx

    if not tree(forest, x + dx, y + dy):
        return False

    if not tree(forest, x + dx - dy, y + size):
        return False

    return tree(forest, x - dy, y + dx)


def part2(input):
    forest = grid.parse(input)

    count = 0
    for x, col in enumerate(forest):
        for y in range(len(col)):
            if tree(forest, x, y):
                for size in range(2, len(forest)):
                    for dx in range(1, size):
                        if is_diamond(forest, x, y, size, dx):
                            count = count + 1
    return part1(input) + count


if __name__ == "__main__":
    main()
