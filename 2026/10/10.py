import collections
import functools
import heapq

from aoc import grid

TARGET = "input.txt"

FIELDS = []


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def parse(lines):
    acc = []
    for line in lines:
        line = line.strip()

        if line != "":
            acc.append(line)
        else:
            FIELDS.append(grid.parse(acc))
            acc = []
    FIELDS.append(grid.parse(acc))


@functools.cache
def single_robot_search(index, start, end):
    if start == end:
        return 0

    field = FIELDS[index]
    seen = set()
    seen.add(start)
    positions = collections.deque([(start, 0)])
    while positions:
        position, steps = positions.popleft()
        steps = steps + 1

        for dir in grid.DIRS:
            neighbour = grid.walk(position, dir)
            if grid.inside(field, neighbour) and grid.get(
                    field, neighbour) != '#' and not neighbour in seen:
                seen.add(neighbour)

                if neighbour == end:
                    return steps

                positions.append((neighbour, steps))

    return 0


def broadcast_search(field_index, robots, shelters):
    field = FIELDS[field_index]

    seen = set()

    positions = [(0, robots, 0)]
    while positions:
        _, robots, steps = heapq.heappop(positions)

        if robots in seen:
            continue

        seen.add(robots)

        if robots == shelters:
            return steps

        steps = steps + 1

        for dir in grid.DIRS:
            new_positions = []
            for robot in robots:
                neighbour = grid.walk(robot, dir)
                if grid.inside(field, neighbour):
                    if grid.get(field, neighbour) == "#":
                        new_positions.append(robot)
                    else:
                        new_positions.append(neighbour)

            remaining = []
            for zipped in zip(new_positions, shelters):
                robot, shelter = zipped
                remaining.append(
                    single_robot_search(field_index, robot, shelter))

            heapq.heappush(
                positions,
                (max(remaining) + steps, tuple(new_positions), steps))

    return 0


def part1(lines):
    parse(lines)

    result = 1
    for index, field in enumerate(FIELDS):
        total = 0
        robots = grid.find_all(field, '@')
        shelters = grid.find_all(field, 'S')
        for zipped in zip(robots, shelters):
            robot, shelter = zipped
            steps = single_robot_search(index, robot, shelter)
            total = total + steps
        result = result * total

    return result


def part2(lines):
    result = 1
    for index, field in enumerate(FIELDS):
        robots = grid.find_all(field, '@')
        shelters = grid.find_all(field, 'S')

        result = result * broadcast_search(index, tuple(robots),
                                           tuple(shelters))

    return result


if __name__ == "__main__":
    main()
