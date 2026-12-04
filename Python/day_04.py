from collections import defaultdict
from typing import List

from aoc import get_lines


def check_sequence(line: str, substring: str) -> bool:
    must_be = defaultdict(set)
    for i in range(0, len(line), len(substring)):
        for j in range(len(substring)):
            if i + j >= len(line):
                break
            if line[i + j] == '?':
                continue
            if substring[j] == '?':
                if line[i + j] != '?':
                    must_be[j].add(line[i + j])
                    if len(must_be[j]) > 1:
                        return False
                continue
            if line[i + j] != substring[j]:
                return False
    return True


def part_1(lines: List[str]) -> int:
    cost = 0
    for l in lines:
        unique_letters = set(l)
        unique_letters.discard("?")
        # only ?
        if len(unique_letters) == 0:
            cost += 1
            continue
        for i in range(len(unique_letters), len(l) + 1):
            sub_string = l[:i]
            if check_sequence(l, sub_string):
                cost += len(sub_string)
                break
    return cost


def part_2(lines: List[str]) -> int:
    return part_1([''.join(lines)])


def main():
    lines = get_lines("input_04.txt")
    print("Part 1:", part_1(lines))  # 7240 too low
    print("Part 2:", part_2(lines))


if __name__ == '__main__':
    main()
