from aoc import grid, intcode, ints

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


# north (1), south (2), west (3), and east (4)
DIRECTIONS = [1, 2, 3, 4]
INVERSE = [2, 1, 4, 3]
CHANGES = [(0, -1), (0, 1), (-1, 0), (1, 0)]

# droid status -> map character for the cell it moved onto
MOVED = {1: ".", 2: "x"}


def recurse(vm: intcode.IntCodeVM, space, position):
    for index, direction in enumerate(DIRECTIONS):
        target = (position[0] + CHANGES[index][0],
                  position[1] + CHANGES[index][1])
        if space[target[0]][target[1]] == " ":
            vm.input(direction)
            next(vm.run())
            status = vm.outputs.popleft()

            match status:
                case 0:
                    # Hit a wall, did not move
                    space[target[0]][target[1]] = "#"
                case 1 | 2:
                    # Moved: 1 onto open floor, 2 onto the oxygen system
                    space[target[0]][target[1]] = MOVED[status]
                    recurse(vm, space, target)

                    # Step back; 2 when stepping back onto the oxygen system
                    vm.input(INVERSE[index])
                    next(vm.run())
                    assert vm.outputs.popleft() != 0


def explore(input):
    program = ints.extract(input[0].strip())

    space = grid.infinigrid(" ")
    space[0][0] = "o"

    vm = intcode.IntCodeVM("robot")
    vm.memory(program)

    recurse(vm, space, (0, 0))

    return grid.materialize(space, " ")


def part1(input):
    maze = explore(input)

    start = grid.find(maze, "o")
    target = grid.find(maze, "x")

    paths, _ = grid.breadth_first_search(maze,
                                         grid.default_validity_walled_grid,
                                         grid.default_directions, start, target)

    return len(paths[0]) - 1


def part2(input):
    maze = explore(input)

    start = grid.find(maze, "x")
    target = (-1, -1)

    _, distances = grid.breadth_first_search(maze,
                                             grid.default_validity_walled_grid,
                                             grid.default_directions, start,
                                             target)

    return max(distances.values())


if __name__ == "__main__":
    main()
