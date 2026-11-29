import collections
import functools
import hashlib
import itertools
import math
from dataclasses import dataclass
from time import sleep

from aoc import graph, grid, intcode, ints, letter, screen

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def is_intersection(camera, x, y):
    if not inside_cell(camera, x, y):
        return False

    if camera[x][y] != '#':
        return False

    return camera[x + 1][y] == '#' and camera[x - 1][y] == '#' and camera[x][
        y + 1] == '#' and camera[x][y - 1] == '#'


def inside_cell(camera, x, y):
    return not (x == 0 or y == 0 or x == len(camera) - 1
                or y == len(camera[0]) - 1)


def count_intersections(camera):
    total = 0

    for x, column in enumerate(camera):
        for y, content in enumerate(column):
            if is_intersection(camera, x, y):
                total = total + x * y

    return total


def read_camera(input):
    program = ints.extract(input[0].strip())

    vm = intcode.IntCodeVM("robot")
    vm.memory(program)
    next(vm.run())

    camera = grid.infinigrid()

    x = 0
    y = 0
    for val in vm.outputs:
        if val == 10:
            y = y + 1
            x = 0
            continue

        camera[x][y] = chr(val)
        x = x + 1

    camera = grid.materialize(camera)
    return camera


# UP, RIGHT, DOWN, LEFT
FACING = [(0, -1), (1, 0), (0, 1), (-1, 0)]
ICONS = ['^', '>', 'v', '<']


def find_start(camera):
    for x, column in enumerate(camera):
        for y, val in enumerate(column):
            # v: 118
            # <: 60
            # >: 62
            # ^: 94
            if val in ICONS:
                return (x, y, ICONS.index(val))

    return (0, 0, 0)


def part1(input):
    camera = read_camera(input)
    # grid.display(camera)
    total = count_intersections(camera)
    return total


def out_of_bounds(camera, next):
    if next[0] < 0 or next[0] == len(camera):
        return True

    return next[1] < 0 or next[1] == len(camera[0])


def generate_instructions(input):
    camera = read_camera(input)
    x, y, dir = find_start(camera)

    instructions = []
    acc = 0
    finished = False

    while not finished:
        next = (x + FACING[dir][0], y + FACING[dir][1])
        left = (x + FACING[(dir - 1) % 4][0], y + FACING[(dir - 1) % 4][1])
        right = (x + FACING[(dir + 1) % 4][0], y + FACING[(dir + 1) % 4][1])

        if out_of_bounds(camera, next) or camera[next[0]][next[1]] == '.':
            # A turn is required

            if acc != 0:
                instructions.append(str(acc))

            if not out_of_bounds(camera,
                                 left) and camera[left[0]][left[1]] == '#':
                acc = 0
                dir = (dir - 1) % 4
                instructions.append('L')
            elif not out_of_bounds(camera,
                                   right) and camera[right[0]][right[1]] == '#':
                acc = 0
                dir = (dir + 1) % 4
                instructions.append('R')
            else:
                finished = True

            continue
        else:
            acc = acc + 1
            x = next[0]
            y = next[1]

    return ','.join(instructions)


def next_function(instructions):
    fun = ''
    length = 20
    found = False

    while length > 0 and not found:
        fun = instructions[0:length]
        count = instructions.count(fun)

        if count > 1 and fun[-1].isdigit():
            found = True

        length = length - 1

    instructions = instructions.replace(fun + ',', '')
    instructions = instructions.replace(fun, '')

    return instructions, fun


def split_instructions(instructions):
    routine = instructions

    instructions, a = next_function(instructions)
    instructions, b = next_function(instructions)
    instructions, c = next_function(instructions)

    routine = routine.replace(a, 'A')
    routine = routine.replace(b, 'B')
    routine = routine.replace(c, 'C')

    return routine, a, b, c


def part2(input):
    routine, a, b, c = split_instructions(generate_instructions(input))

    # Instructions for my input:
    # L,12,L,12,R,12,L,12,L,12,R,12,L,8,L,8,R,12,L,8,L,8,L,10,R,8,R,12,L,10,R,8,R,12,L,12,L,12,R,12,L,8,L,8,R,12,L,8,L,8,L,10,R,8,R,12,L,12,L,12,R,12,L,8,L,8,R,12,L,8,L,8
    #
    # A: L,12,L,12,R,12
    # B: L,8,L,8,R,12,L,8,L,8
    # C: R,12,L,8,L,8
    #
    # Routine: A,A,B,C,C,A,B,C,A,C,C
    choice = 'n'

    inputs = [routine, a, b, c, choice]

    program = ints.extract(input[0].strip())
    program[0] = 2

    vm = intcode.IntCodeVM("robot")
    vm.memory(program)
    next(vm.run())

    for inp in inputs:
        for char in inp:
            vm.input(ord(char))
            next(vm.run())

        vm.input(ord('\n'))
        next(vm.run())

    return vm.outputs[-1]


if __name__ == "__main__":
    main()
