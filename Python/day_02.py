from aoc import input_as_str
from collections import Counter

def part_1(points,program):
    pos = 0
    distance = 0
    for p in program:
        idx, tmp = calc_distance(p, points, pos)
        distance += tmp
        pos = idx
    return distance


def calc_distance(p, points: str, pos: int) -> tuple[int, int]:
    idx = points.index(p)
    tmp = idx - pos
    if tmp <= 0:
        tmp += len(points)
    return idx, tmp


def part_2(points, program):
    pos = 0
    distance = 0
    cnt = Counter(program)
    while len(cnt) > 0:
        tmp_max = 0
        p, idx_max = None, 0
        for k in cnt.keys():
            idx, tmp = calc_distance(k, points, pos)
            if tmp > tmp_max:
                tmp_max = tmp
                idx_max = idx
                p = k
        distance += tmp_max + len(points)* (cnt[p]- 1)
        pos = idx_max
        del cnt[p]
    return distance

def main():
    program = input_as_str("input_02.txt")
    points = "roygbv"
    print("Part 1:", part_1(points, program))
    print("Part 2:", part_2(points, program))


if __name__ == '__main__':
    main()
