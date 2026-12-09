from aoc import grid

TARGET = "input.txt"

COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

TRACES = ['-', '|', 'F', '7', 'J', 'L']

CONNECTS = {
    'F': [(1, 0), (0, 1)],
    '-': [(-1, 0), (1, 0)],
    '|': [(0, -1), (0, 1)],
    '7': [(-1, 0), (0, 1)],
    'L': [(1, 0), (0, -1)],
    'J': [(-1, 0), (0, -1)],
}

ALLOWED_NEIGHBOURS = {
    (1, 0): ['.', '-', '7', 'J'],
    (0, 1): ['.', '|', 'J', 'L'],
    (-1, 0): ['.', '-', 'F', 'L'],
    (0, -1): ['.', '|', 'F', '7'],
}


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


def cost(board):
    total = 0
    for x, col in enumerate(board):
        for y, val in enumerate(col):
            if val != '#' and val != '.':
                total = total + COSTS[val] * (1 + y + 1000 * x)

    return total


def fits(board, point, trace):
    required = []
    for direction in grid.DIRS:
        neighbour = grid.walk(point, direction)
        if not grid.inside(board, neighbour):
            continue

        value = grid.get(board, neighbour)
        inverse = (-direction[0], -direction[1])
        if value in TRACES and inverse in CONNECTS[value]:
            required.append(direction)

    for req in required:
        if req not in CONNECTS[trace]:
            return False

    for direction in CONNECTS[trace]:
        neighbour = grid.walk(point, direction)
        if not grid.inside(board, neighbour):
            return False

        value = grid.get(board, neighbour)
        if value not in ALLOWED_NEIGHBOURS[direction]:
            return False

    return True


def trace_walk(board, start):
    previous = None
    current = start
    path = [start]
    seen = {start}
    while True:
        exits = [
            grid.walk(current, direction)
            for direction in CONNECTS[grid.get(board, current)]
        ]
        following = exits[0] if exits[0] != previous else exits[1]
        if following == start:
            return True, path
        if not grid.inside(board, following):
            return False, path
        if grid.get(board, following) not in TRACES:
            return False, path
        if following in seen:
            return False, path

        previous, current = current, following
        path.append(current)
        seen.add(current)


def traces_of(board):
    return [(x, y) for x, col in enumerate(board) for y, val in enumerate(col)
            if val in TRACES]


def single_loop(board):
    traces = traces_of(board)
    if not traces:
        return False

    closed, path = trace_walk(board, traces[0])
    return closed and len(path) == len(traces)


def has_closed_loop(board, points):
    visited = set()
    for point in points:
        if point in visited:
            continue

        closed, path = trace_walk(board, point)
        if closed:
            return True
        visited.update(path)

    return False


def neighbours(board, point):
    for direction in grid.DIRS:
        neighbour = grid.walk(point, direction)
        if grid.inside(board, neighbour):
            yield neighbour


def every_point(board):
    return [(x, y) for x in range(len(board)) for y in range(len(board[0]))]


def possible_shapes(board, point):
    val = grid.get(board, point)

    if val != '.':
        return []

    possibilities = []
    for trace in TRACES:
        if fits(board, point, trace):
            possibilities.append(trace)

    return possibilities


def branch(board):
    """ When we are stuck, find the first undecided cell and make a decision """
    boards = []
    for x, col in enumerate(board):
        for y, val in enumerate(col):
            if val == ".":
                possibilities = possible_shapes(board, (x, y))
                for possibility in possibilities:
                    new = [col[:] for col in board]
                    new[x][y] = possibility
                    boards.append((new, (x, y)))

                return boards
    return []


def infer(board, points):
    queue = [point for point in points if grid.get(board, point) == '.']
    pending = set(queue)
    placed = []
    while queue:
        point = queue.pop()
        pending.discard(point)

        shapes = possible_shapes(board, point)
        if not shapes:
            return None
        if len(shapes) > 1:
            continue

        board[point[0]][point[1]] = shapes[0]
        placed.append(point)
        for neighbour in neighbours(board, point):
            if grid.get(board, neighbour) == '.' and neighbour not in pending:
                queue.append(neighbour)
                pending.add(neighbour)

    return placed


def part1(lines):
    board = grid.parse(lines)
    infer(board, every_point(board))
    return cost(board)


def part2(lines):
    board = grid.parse(lines)

    boards = [(board, None)]
    while len(boards) > 0:
        board, chosen = boards.pop()

        if chosen is None:
            placed = infer(board, every_point(board))
        else:
            placed = infer(board, list(neighbours(board, chosen)))
        if placed is None:
            continue

        new_tiles = traces_of(board) if chosen is None else [chosen] + placed
        if any('.' in col
               for col in board) and has_closed_loop(board, new_tiles):
            continue

        alternatives = branch(board)
        if len(alternatives) == 0 and single_loop(board):
            return cost(board)

        boards.extend(alternatives)

    return 0


if __name__ == "__main__":
    main()
