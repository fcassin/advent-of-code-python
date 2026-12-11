from dataclasses import dataclass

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


@dataclass(frozen=True, order=True)
class Range:
    min: int = 0
    max: int = 0

    def undo_plus(self, var):
        min = self.min - var
        max = self.max - var

        return Range(min, max)

    def undo_minus(self, var):
        min = var - self.min
        max = var - self.max

        return Range(max, min)

    def __len__(self):
        return self.max - self.min + 1

    def overlap(self, r: Range):
        if self.max + 1 >= r.min:
            return Range(self.min, r.max)

        return None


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
                undone = r.undo_plus(int(split[4]))
            else:
                undone = r.undo_minus(int(split[2]))

            if "if" not in split:
                next.append(undone)
                continue

            op = split[7]
            pivot = int(split[8])

            if op == ">":
                # applied
                potential = Range(max(undone.min, pivot + 1), undone.max)
                if potential.min <= potential.max:
                    next.append(potential)

                # unapplied
                potential = Range(r.min, min(pivot, r.max))
                if potential.min <= potential.max:
                    next.append(potential)

            else:
                # applied
                potential = Range(undone.min, min(pivot - 1, undone.max))
                if potential.min <= potential.max:
                    next.append(potential)

                # unapplied
                potential = Range(max(r.min, pivot), r.max)
                if potential.min <= potential.max:
                    next.append(potential)

        # Sort resulting `next`
        next = sorted(next)
        # Simplify overlapping ranges
        if next:
            simplified = []
            current = next[0]
            for i in range(1, len(next)):
                new = current.overlap(next[i])
                if new:
                    current = new
                else:
                    simplified.append(current)
                    current = next[i]
            simplified.append(current)

            next = simplified

        ranges = next

    return sum(len(r) for r in ranges)


if __name__ == "__main__":
    main()
