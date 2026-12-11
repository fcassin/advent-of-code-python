import collections
import functools
import hashlib
import itertools
import math
from dataclasses import dataclass

from aoc import graph, grid, intcode, ints, letter, screen

TARGET = "example.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def part1(lines):
    for line in lines:
        line = line.strip()

        print(line)

    return 0


def part2(lines):
    return 0


if __name__ == "__main__":
    main()
