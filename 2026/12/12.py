import collections
import heapq
import math
from dataclasses import dataclass

from aoc import grid

TARGET = "example.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


@dataclass(frozen=True)
class Room:
    recursive: list[list[str]]
    mundane: list[list[str]]


def parse_rooms(lines):
    rooms = {}

    name = None
    recursive = []
    mundane = []
    mundane_mode = False
    for line in lines:
        line = line.strip()

        if line != "":
            if "Room" in line:
                name = line.split()[1].replace("\"", "").replace(":", "")
                continue

            if not mundane_mode:
                recursive.append(line)
                continue
            else:
                mundane.append(line)
                continue

        else:
            if recursive and mundane:
                room = Room(grid.parse(recursive), grid.parse(mundane))
                rooms[name] = room
                name = None
                recursive = []
                mundane = []
                mundane_mode = False
            elif recursive:
                mundane_mode = True

    return rooms


def bfs(room, start, stop):
    seen = set()
    positions = collections.deque([(start, 0)])

    while positions:
        position, steps = positions.popleft()

        if position in seen:
            continue
        seen.add(position)

        if position == stop:
            return steps

        for dir in grid.DIRS:
            new = grid.walk(position, dir)
            if grid.inside(room, new) and grid.get(room, new) != '#':
                positions.append((new, steps + 1))

    return math.inf


def dijkstra(maze, costs, start_pos: tuple, start: str, stop_pos: tuple,
             stop: str):
    seen = set()
    positions = [(0, start_pos, start)]

    while positions:
        steps, position, side = heapq.heappop(positions)

        if (position, side) in seen:
            continue
        seen.add((position, side))

        if (position, side) == (stop_pos, stop):
            return steps

        # Two kinds of move
        # - traversing the room
        # - going through a door and changing coordinates
        room = grid.get(maze, position)
        for cardinal in grid.CARDINALS:
            # Traverse the room
            if cardinal != side:
                cost = costs[room][(side, cardinal)]
                if cost == math.inf:
                    continue
                heapq.heappush(positions, (steps + cost, position, cardinal))

        # Walk out of the door
        move_index = grid.CARDINALS.index(side)
        opposite = grid.CARDINALS[(move_index + 2) % 4]

        move = grid.DIRS[move_index]
        new = grid.walk(position, move)
        if grid.inside(maze, new):
            heapq.heappush(positions, (steps + 1, new, opposite))

    return math.inf


def compute_costs(room):
    costs = {}

    size = len(room)
    middle = size // 2

    # RIGHT, DOWN, LEFT, UP
    doors = [(size - 1, middle), (middle, size - 1), (0, middle), (middle, 0)]
    for i, start in enumerate(grid.CARDINALS):
        for j, stop in enumerate(grid.CARDINALS):
            if start != stop:
                steps = bfs(room, doors[i], doors[j])
                costs[(start, stop)] = steps

    return costs


def compute_recursive_costs(room, costs):
    room_costs = {}

    size = len(room)
    middle = size // 2

    # RIGHT, DOWN, LEFT, UP
    doors = [(size - 1, middle), (middle, size - 1), (0, middle), (middle, 0)]
    for i, start in enumerate(grid.CARDINALS):
        for j, stop in enumerate(grid.CARDINALS):
            if start != stop:
                steps = dijkstra(room, costs, doors[i], start, doors[j], stop)
                room_costs[(start, stop)] = steps

    return room_costs


def traverse_maze(room, costs):
    size = len(room)
    return dijkstra(room, costs, (0, size // 2), 'W', (size - 1, size // 2),
                    'E')


def part1(lines):
    rooms = parse_rooms(lines)

    costs = {}
    for name, room in rooms.items():
        costs[name] = compute_costs(room.mundane)

    maze = rooms['T'].recursive
    level = 1

    deeper_costs = {}
    for level in range(1, 9):
        deeper_costs = {}
        for name, room in rooms.items():
            deeper_costs[name] = compute_recursive_costs(room.recursive, costs)
        costs = deeper_costs

    print(traverse_maze(maze, costs))

    # print(simple_to_dijkstra(maze, costs))

    return 0


def part2(lines):
    return 0


if __name__ == "__main__":
    main()
