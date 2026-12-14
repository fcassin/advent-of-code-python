import collections
import copy
import itertools

import png

# RIGHT, DOWN, LEFT, UP
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
CARDINALS = ['E', 'S', 'W', 'N']


def default_directions(path):
    return DIRS


def manhattan(a, b=(0, 0)):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def walk(point, move) -> tuple[int, int]:
    return (point[0] + move[0], point[1] + move[1])


# TODO: Make a class and bind some methods to it
def get(grid, point):
    return grid[point[0]][point[1]]


# TODO: Update depth_first_search to match changes in breadth_first_search
# target should be switched to target_coordinate
# A mechanism to track shortest paths should be added
def depth_first_search(grid, valid_func, directions, starting_coordinate,
                       target):
    valid_paths = []

    start = [starting_coordinate]
    paths = [start]

    while len(paths) > 0:
        path = paths.pop()
        current = path[len(path) - 1]

        for direction in directions:
            next = (current[0] + direction[0], current[1] + direction[1])

            if valid_func(grid, current, next):
                new_path = copy.deepcopy(path)
                new_path.append(next)

                if grid[next[0]][next[1]] == target:
                    valid_paths.append(new_path)
                else:
                    paths.append(new_path)

    return valid_paths


def breadth_first_search(
    grid,
    valid_func,
    dir_func,
    starting_coordinate,
    target_coordinate,
    memoize=True,
    max_steps=None,
):
    shortest_paths = {}
    valid_paths = []

    start = [starting_coordinate]
    paths = [start]

    while len(paths) > 0:
        path = paths.pop()
        current = path[len(path) - 1]

        if current == target_coordinate:
            continue

        if memoize:
            if current in shortest_paths and len(
                    path) > shortest_paths[current]:
                continue
            shortest_paths[current] = len(path) - 1

        if max_steps is not None:
            if len(path) > max_steps:
                continue
        elif len(valid_paths) > 0 and len(path) > len(valid_paths[0]):
            continue

        for direction in dir_func(path):
            next = (current[0] + direction[0], current[1] + direction[1])

            if valid_func(grid, current, next):
                new_path = copy.deepcopy(path)
                new_path.append(next)

                if next == target_coordinate:
                    valid_paths.append(new_path)
                else:
                    paths = [new_path] + paths

    return (valid_paths, shortest_paths)


def default_validity(map, current, next):
    """default_validity checks if an attempted `next` move is legal.
    ie: it checks if it not out of bound and not a wall"""
    _ = current  # Unused in this default implementation
    width = len(map)
    height = len(map[0])

    if next[0] >= 0 and next[0] < width and next[1] >= 0 and next[1] < height:
        return map[next[0]][next[1]] != "#"

    return False


def infinigrid(fill="."):
    return collections.defaultdict(
        lambda: collections.defaultdict(lambda: fill))


def materialize(
    infinigrid: collections.defaultdict[int, collections.defaultdict[int, str]],
    fill=".",
):
    xs = [x for x, column in infinigrid.items() if len(column) > 0]
    ys = [y for column in infinigrid.values() for y in column]

    if len(xs) == 0 or len(ys) == 0:
        return []

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    width = max_x - min_x + 1
    height = max_y - min_y + 1

    grid = [[fill] * height for _ in range(width)]
    for x, column in infinigrid.items():
        for y, val in column.items():
            grid[x - min_x][y - min_y] = val

    return grid


def find(grid, value) -> tuple[int, int] | None:
    """Return the (x, y) of the first cell equal to value, or None if absent."""
    for x, column in enumerate(grid):
        for y, cell in enumerate(column):
            if cell == value:
                return (x, y)
    return None


def find_all(grid, value) -> list[tuple[int, int]]:
    values = []
    for x, column in enumerate(grid):
        for y, cell in enumerate(column):
            if cell == value:
                values.append((x, y))
    return values


def scan(grid):
    """For each cell in the grid that is neither a wall (#), nor empty space (.),
    note the coordinate as a tuple and insert it into a map.
    This assumes only one of each different symbols exists."""
    found = {}
    for x, column in enumerate(grid):
        for y, cell in enumerate(column):
            if cell != "#" and cell != ".":
                found[cell] = (x, y)

    return found


def inside(grid, point):
    return 0 <= point[0] < len(grid) and 0 <= point[1] < len(grid[0])


def parse(input):
    return transpose([list(line.strip()) for line in input])


def flip_vertical(grid):
    cols = len(grid)
    rows = len(grid[0])

    transposed = [[0] * rows for _ in range(cols)]

    for y in range(rows):
        for x in range(cols):
            transposed[x][y] = grid[x][rows - 1 - y]

    return transposed


def transpose(grid):
    rows = len(grid)
    cols = len(grid[0])

    transposed = [['.'] * rows for _ in range(cols)]

    for y in range(rows):
        for x in range(cols):
            transposed[x][y] = grid[y][x]

    return transposed


def rotate_clockwise(grid):
    return transpose(flip_vertical(grid))


def rotate_counterclockwise(grid):
    return flip_vertical(transpose(grid))


def display(grid):
    cols = len(grid)
    rows = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            print(grid[c][r], end="")
        print()


def to_png(grid, name):
    width = len(grid)
    height = len(grid[0])

    cols = []
    for y in range(height):
        row = []
        for x in range(width):
            if grid[x][y] == ".":
                row.append(0)
            else:
                row.append(255)

        cols.append(row)

    png.from_array(cols, mode="L").save("png/" + name + ".png")
