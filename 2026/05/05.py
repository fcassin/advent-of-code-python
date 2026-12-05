import collections
import itertools
from dataclasses import dataclass

from aoc import ints

TARGET = "input.txt"
MAX_DIGITS = 4


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


@dataclass
class Microwave:
    display: str = "0"

    def append(self, a: str):
        if self.display == "0":
            self.display = a
        else:
            candidate = self.display + a
            if len(candidate) <= MAX_DIGITS:
                self.display = candidate

    def multiply(self, a: str):
        candidate = str(int(self.display) * int(a))
        if len(candidate) <= MAX_DIGITS:
            self.display = candidate

    def divide(self, a: str):
        self.display = str(int(self.display) // int(a))

    def replace(self, a: str, b: str):
        if len(b) == 1:
            self.display = self.display.replace(a, b)

    def octal(self):
        candidate = format(int(self.display), "o")
        if len(candidate) <= MAX_DIGITS:
            self.display = candidate

    def backspace(self):
        if len(self.display) == 1:
            self.display = "0"
        else:
            self.display = self.display[:-1]

    def apply(self, instructions):
        for instruction in instructions:
            getattr(self, instruction[0])(*instruction[1:])


def parse_instructions(input):
    instructions = []

    for raw in input[0].split(" "):
        if "bksp" in raw:
            instructions.append(("backspace", ))
            continue

        if "oct" in raw:
            instructions.append(("octal", ))
            continue

        if "->" in raw:
            values = ints.extract(raw)
            instructions.append(("replace", str(values[0]), str(values[1])))
            continue

        if "/" in raw:
            values = ints.extract(raw)
            instructions.append(("divide", str(values[0])))
            continue

        if "*" in raw:
            values = ints.extract(raw)
            instructions.append(("multiply", str(values[0])))
            continue

        values = ints.extract(raw)
        instructions.append(("append", str(values[0])))

    return instructions


def part1(input):
    instructions = parse_instructions(input)

    results = set()
    sequences = itertools.chain.from_iterable(
        itertools.product(instructions, repeat=r) for r in range(1, 4))
    for seq in sequences:
        microwave = Microwave()
        microwave.apply(seq)
        results.add(microwave.display)

    return sum(int(r) for r in results)


def apply_instruction(display, instruction):
    microwave = Microwave(display)
    microwave.apply([instruction])
    return microwave.display


def part2(input):
    instructions = parse_instructions(input)

    seen = {"0"}
    displays = collections.deque(["0"])
    while displays:
        display = displays.popleft()

        for instruction in instructions:
            result = apply_instruction(display, instruction)

            if result not in seen:
                seen.add(result)
                displays.append(result)

    return sum(int(s) for s in seen)


if __name__ == "__main__":
    main()
