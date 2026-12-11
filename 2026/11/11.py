import collections
import functools
import hashlib
import itertools
import math
from dataclasses import dataclass

from aoc import graph, grid, intcode, ints, letter, screen

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def part1(lines):
    acc = 2026
    for line in lines:
        line = line.strip()

        split = line.split(" ")

        if "<" in split and acc >= int(split[8]):
            continue

        if ">" in split and acc <= int(split[8]):
            continue

        if split[3] == "+":
            acc = acc + int(split[4])

        if split[3] == "-":
            acc = int(split[2]) - acc

    return acc


def add_range(minimum, maximum, variable):
    minimum = minimum - int(variable)
    maximum = maximum - int(variable)

    return minimum, maximum


def minus_range(minimum, maximum, variable):
    minimum = int(variable) - minimum
    maximum = int(variable) - maximum

    return maximum, minimum


@dataclass(frozen=True, order=True)
class Range:
    min: int = 0
    max: int = 0

    def plus(self, var):
        min = self.min - var
        max = self.max - var

        return Range(min, max)

    def minus(self, var):
        min = var - self.min
        max = var - self.max

        return Range(max, min)

    def __len__(self):
        return self.max - self.min + 1

    def overlap(self, r: Range):
        if self.max + 1 >= r.min:
            return True, Range(self.min, r.max)

        return False, None


def part2(lines):
    """
        by hand
            [(2026, 2026)] start
                acc = acc + -359
            [(2385, 2385)] plus
                acc = 4769 - acc if acc < 2385
            [(2384, 2385)] less than minus
                acc = acc + -1 if acc < 2384 
            [(2384, 2385)] less than plus
                acc = 4765 - acc if acc < 2382 
            [(2380, 2381), (2384, 2385)] less than minus
                acc = acc + 1 if acc > 2380
            [(2380, 2380), (2383, 2384)] more than plus
    """

    ranges = [Range(2026, 2026)]
    for line in reversed(lines):
        line = line.strip()

        split = line.split(" ")

        next = []
        for r in ranges:
            # Undo step
            undone = None
            if split[3] == "+":
                undone = r.plus(int(split[4]))
            else:
                undone = r.minus(int(split[2]))

            if "if" not in split:
                next.append(undone)
                continue

            op = split[7]
            pivot = int(split[8])

            if op == ">":
                # applied
                if undone.max > pivot:
                    if undone.min <= pivot:
                        next.append(Range(pivot + 1, undone.max))
                    else:
                        next.append(undone)

                # unapplied
                if r.min <= pivot:
                    if r.max > pivot:
                        next.append(Range(r.min, pivot))
                    else:
                        next.append(r)

            else:
                # applied
                if undone.min < pivot:
                    if undone.max >= pivot:
                        next.append(Range(undone.min, pivot - 1))
                    else:
                        next.append(undone)

                # unapplied
                if r.max >= pivot:
                    if r.min < pivot:
                        next.append(Range(pivot, r.max))
                    else:
                        next.append(r)

        # Sort resulting `next`
        next = sorted(next)
        # Simplify overlapping ranges
        if len(next) > 1:
            simplified = []
            current = next[0]
            for i in range(1, len(next)):
                assert isinstance(current, Range)
                overlap, new = current.overlap(next[i])
                if overlap:
                    current = new
                else:
                    simplified.append(current)
                    current = next[i]
            simplified.append(current)

            next = simplified

        ranges = next

    acc = 0
    for r in ranges:
        acc = acc + len(r)
    return acc


if __name__ == "__main__":
    main()
