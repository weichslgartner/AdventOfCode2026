from aoc import get_lines
from collections import Counter
from math import prod

def parse_input(lines: list[str]) -> list[int]:
    cnt = Counter(map(int, lines))
    return sorted(cnt, key=cnt.__getitem__)

def part_1(sorted_cnt: list[int]) -> int:
    return prod(sorted_cnt[-3:])

def part_2(sorted_cnt: list[int]) -> int:
    return prod(sorted_cnt[:3])


def main():
    lines = get_lines("input_01.txt")
    lines = parse_input(lines)
    print("Part 1:", part_1(lines))
    print("Part 2:", part_2(lines))


if __name__ == '__main__':
    main()
