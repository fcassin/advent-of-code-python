import re


def extract(line):
    return [int(val) for val in re.findall("-?[\\d]+", line)]


def extract_one(line):
    match = re.search(r"-?\d+", line)
    if match is None:
        raise ValueError(f"no integer in {line!r}")
    return int(match.group(0))


def extract_contiguous(line):
    yield from map(int, line.strip())
