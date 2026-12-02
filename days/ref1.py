"""Day 1: multiply the three most / least frequent IDs read from stdin."""

import math
import sys
from collections import Counter


def part1(counts: Counter[str]) -> int:
    return math.prod(int(id_) for id_, _ in counts.most_common(3))


def part2(counts: Counter[str]) -> int:
    return math.prod(int(id_) for id_, _ in counts.most_common()[-3:])


def main() -> None:
    counts = Counter(line.strip() for line in sys.stdin if line.strip())
    print("part1:", part1(counts))
    print("part2:", part2(counts))


if __name__ == "__main__":
    main()
