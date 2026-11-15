import functools
import itertools

TARGET = "input.txt"


def main():
    with open(TARGET, "r") as input_file:
        print(part1(input_file.readlines()))

    with open(TARGET, "r") as input_file:
        print(part2(input_file.readlines()))


BASE_PATTERN = [0, 1, 0, -1]


@functools.cache
def build_pattern(index, length):
    return list(
        itertools.islice(
            itertools.cycle(
                itertools.chain.from_iterable(
                    itertools.repeat(char, index) for char in BASE_PATTERN)), 1,
            length + 1))


def flawed_frequency_transform(signal):
    accumulator = []
    for index, _ in enumerate(signal):
        pattern = build_pattern(index + 1, len(signal))

        total = 0
        for position, char in enumerate(signal):
            total += int(char) * pattern[position]

        unit = abs(total) % 10
        accumulator.append(unit)

    return "".join(map(str, accumulator))


def part1(input):
    signal = ""
    for line in input:
        signal = line.strip()

    for _ in range(100):
        signal = flawed_frequency_transform(signal)

    return signal[0:8]


def fast_fft(signal):
    signal = reversed(list(signal))
    accumulated = itertools.accumulate(signal)
    moduloed = (var % 10 for var in accumulated)
    return reversed(list(moduloed))


def part2(input):
    signal = ""
    for line in input:
        signal = line.strip()

    offset = signal[:7]

    assert int(offset) > (len(signal) * 10000) // 2

    real = signal * 10000
    sub = real[int(offset):]

    signal_array = [int(char) for char in sub]

    for _ in range(100):
        signal_array = fast_fft(signal_array)

    sub = "".join(map(str, signal_array))

    return sub[:8]


if __name__ == "__main__":
    main()
