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


def is_rectangle(forest, x, y, test):
    return (
        test != 0
        and forest[x + test][y] == "#"
        and forest[x][y + test] == "#"
        and forest[x + test][y + test] == "#"
    )


def part1(input):
    forest = grid.parse(input)
    grid.display(forest)

    count = 0
    for x, col in enumerate(forest):
        for y, val in enumerate(col):
            if val == "#":
                x_dist = len(forest) - x
                y_dist = len(forest) - y
                distance = min(x_dist, y_dist)

                if distance != 1:
                    for test in range(distance):
                        if is_rectangle(forest, x, y, test):
                            count = count + 1

    return count


def tree(forest, x, y):
    return forest[x][y] == "#"


# TODO: Move this into grid
def inside(forest, x, y):
    return 0 <= x < len(forest) and 0 <= y < len(forest[0])


def count_diamond(forest, x, y):
    count = 0

    for test in range(len(forest)):
        if test >= 2:
            for dx in range(test):
                dy = test - dx

                if dx == 0 or dy == 0:
                    continue

                # if dx != 3 or dy != 1:
                #     continue

                # print(x, y, dx, dy)

                test_x = x + dx
                test_y = y + dy

                if not inside(forest, test_x, test_y) or not tree(
                    forest, test_x, test_y
                ):
                    # print("False A")
                    continue

                test_x = x + dx - dy
                test_y = y + test

                if not inside(forest, test_x, test_y) or not tree(
                    forest, test_x, test_y
                ):
                    # print("False B")
                    continue

                test_x = x - dy
                test_y = y + dx

                if not inside(forest, test_x, test_y) or not tree(
                    forest, test_x, test_y
                ):
                    # print("False C")
                    continue

                print("Is diamond", x, y, dx, dy)
                count = count + 1

    return count


def part2(input):
    forest = grid.parse(input)
    grid.display(forest)

    count = 0
    for x, col in enumerate(forest):
        for y, val in enumerate(col):
            if val == "#":
                x_dist = len(forest) - x
                y_dist = len(forest) - y
                distance = min(x_dist, y_dist)

                if distance != 1:
                    for test in range(distance):
                        if is_rectangle(forest, x, y, test):
                            count = count + 1

                    count = count + count_diamond(forest, x, y)
    return count


if __name__ == "__main__":
    main()
