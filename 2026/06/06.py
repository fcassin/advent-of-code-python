import collections
import functools
import hashlib
import itertools
import math
from dataclasses import dataclass
from statistics import correlation

from aoc import graph, grid, intcode, ints, letter, screen

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def parse_connections(input):
    links = collections.defaultdict(list)

    for line in input:
        line = line.strip()
        piece, connections = line.split("-")

        for connection in connections.split(","):
            links[piece].append(connection)
            links[connection].append(piece)

    return links


def peel(connections):
    to_remove = set()
    for piece, links in connections.items():
        # TODO: const?
        if len(links) != 4:
            to_remove.add(piece)

    new = collections.defaultdict(list)
    for piece, links in connections.items():
        if piece not in to_remove:
            new[piece] = []
            for link in links:
                if link not in to_remove:
                    new[piece].append(link)

    return new


def part1(input):
    connections = parse_connections(input)

    while len(connections) > 1:
        connections = peel(connections)

    return next(iter(connections.keys()))


# NOTE: Can we do this without returns?
def build(puzzle, connections):
    first_corner = ""
    for piece, links in connections.items():
        if len(links) == 2:
            first_corner = piece
            break

    x = 0
    y = 0

    placed = set()
    placed.add(first_corner)

    puzzle[x][y] = first_corner
    neighbours = sorted(connections[first_corner])

    puzzle[x + 1][y] = neighbours[0]
    puzzle[x][y + 1] = neighbours[1]

    placed.add(neighbours[0])
    placed.add(neighbours[1])

    current = neighbours[0]
    for xx in range(2, 41):
        potential = connections[current]
        potential = sorted(potential, key=lambda p: len(connections[p]))

        for pp in potential:
            if pp not in placed:
                current = pp
                placed.add(current)
                puzzle[xx][y] = current
                break

    current = neighbours[1]
    for yy in range(2, 41):
        potential = connections[current]
        potential = sorted(potential, key=lambda p: len(connections[p]))

        for pp in potential:
            if pp not in placed:
                current = pp
                placed.add(current)
                puzzle[x][yy] = current
                break

    for xx in range(1, 41):
        for yy in range(1, 41):
            top = puzzle[xx][yy - 1]
            left = puzzle[xx - 1][yy]

            ts = set(connections[top])
            ls = set(connections[left])

            s = ts.intersection(ls)
            for piece in s:
                if piece not in placed:
                    placed.add(piece)
                    puzzle[xx][yy] = piece
                    break

    return puzzle


TARGETS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def verify(puzzle):
    coordinates = grid.find(puzzle, "1")
    if coordinates is None:
        return False, (0, 0)

    target_x, target_y = TARGETS["1"]
    vector = (target_x - coordinates[0], target_y - coordinates[1])

    for light, (x, y) in TARGETS.items():
        local_x, local_y = x - vector[0], y - vector[1]
        if not grid.inside(puzzle, (local_x, local_y)):
            return False, vector
        if puzzle[local_x][local_y] != light:
            return False, vector

    return True, vector


def orient(puzzle):
    puzzle = grid.materialize(puzzle)

    for rotation in range(4):
        print(rotation)
        verified, vector = verify(puzzle)
        if verified:
            return puzzle, vector

        puzzle = grid.flip_vertical(puzzle)
        verified, vector = verify(puzzle)
        if verified:
            return puzzle, vector
        puzzle = grid.flip_vertical(puzzle)

        puzzle = grid.rotate_clockwise(puzzle)

    return None, (0, 0)


def part2(input):
    connections = parse_connections(input)
    puzzle = grid.infinigrid()

    # Since there WAS a middle piece in part 1, we will assume the puzzle
    # is a scare of dimension 41x41
    puzzle = build(puzzle, connections)
    puzzle, vector = orient(puzzle)

    coordinates = grid.find(puzzle, "2026")

    print("coordinates", coordinates, "vector", vector)
    answer = ""
    if coordinates is not None:
        print(coordinates[0] + vector[0])
        print(coordinates[1] + vector[1])

        answer = ",".join(
            [str(coordinates[0] + vector[0]),
             str(coordinates[1] + vector[1])])

    return answer


if __name__ == "__main__":
    main()
