import heapq
from collections import deque

from aoc import grid

# TARGET = "example.txt"
# TARGET = "example2.txt"
# TARGET = "example3.txt"
# TARGET = "example4.txt"
# TARGET = "example5.txt"
TARGET = "input.txt"
TARGET2 = "input2.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET2, "r") as input_file:
        print(part2(input_file.readlines()))


def build_graph(maze):
    pois = {}
    for r, row in enumerate(maze):
        for c, val in enumerate(row):
            if val in ['@', '1', '2', '3', '4'] or 'a' <= val <= 'z':
                pois[val] = (r, c)

    graph = {}
    for start_node, (sr, sc) in pois.items():
        # BFS from each POI to find distances & required doors to other keys
        queue = deque([(sr, sc, 0, 0)])  # r, c, dist, doors_mask
        seen = {(sr, sc)}
        graph[start_node] = []

        while queue:
            r, c, dist, doors = queue.popleft()
            cell = maze[r][c]

            if 'a' <= cell <= 'z' and cell != start_node:
                key_bit = 1 << (ord(cell) - ord('a'))
                graph[start_node].append((cell, dist, doors, key_bit))
                # Don't stop; you can walk past a key to reach others

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if (nr, nc) not in seen and maze[nr][nc] != '#':
                    seen.add((nr, nc))
                    ncell = maze[nr][nc]
                    ndoors = doors
                    if 'A' <= ncell <= 'Z':
                        ndoors |= 1 << (ord(ncell) - ord('A'))
                    queue.append((nr, nc, dist + 1, ndoors))
    return graph


def solve(maze):
    graph = build_graph(maze)
    target_mask = (1 << (len(graph) - 1)) - 1  # All keys except '@'

    pq = [(0, '@', 0)]  # (steps, current_node, collected_keys_mask)
    min_steps = {('@', 0): 0}

    while pq:
        steps, curr, keys = heapq.heappop(pq)

        if keys == target_mask:
            return steps

        if steps > min_steps.get((curr, keys), float('inf')):
            continue

        for next_key, dist, req_doors, key_bit in graph[curr]:
            # Skip if we already have this key or lack required doors
            if (keys & key_bit) or (keys & req_doors) != req_doors:
                continue

            new_keys = keys | key_bit
            new_steps = steps + dist
            state = (next_key, new_keys)

            if new_steps < min_steps.get(state, float('inf')):
                min_steps[state] = new_steps
                heapq.heappush(pq, (new_steps, next_key, new_keys))


def bot_solve(maze):
    graph = build_graph(maze)
    target_mask = (1 << (len(graph) - 4)) - 1  # All keys except '@'

    pq: list[tuple[int, tuple[str, ...], int]] = [
        (0, ('1', '2', '3', '4'), 0)
    ]  # (steps, current_nodes, collected_keys_mask)
    min_steps: dict[tuple[tuple[str, ...], int], int] = {
        (('1', '2', '3', '4'), 0): 0
    }

    while pq:
        steps, curr, keys = heapq.heappop(pq)

        if keys == target_mask:
            return steps

        if steps > min_steps.get((curr, keys), float('inf')):
            continue

        for index, robot in enumerate(curr):
            for next_key, dist, req_doors, key_bit in graph[robot]:
                # Skip if we already have this key or lack required doors
                if (keys & key_bit) or (keys & req_doors) != req_doors:
                    continue

                new_keys = keys | key_bit
                new_steps = steps + dist

                next_pos = curr[:index] + (next_key, ) + curr[index + 1:]
                state = (next_pos, new_keys)

                if new_steps < min_steps.get(state, float('inf')):
                    min_steps[state] = new_steps
                    heapq.heappush(pq, (new_steps, next_pos, new_keys))


def part1(input):
    maze = grid.parse(input)
    # grid.display(maze)

    steps = solve(maze)

    return steps


def part2(input):
    maze = grid.parse(input)
    # grid.display(maze)

    steps = bot_solve(maze)

    return steps


if __name__ == "__main__":
    main()
