from collections import Counter

from aoc import input_as_str


def calc_distance(p: str, points: str, pos: int) -> tuple[int, int]:
    idx = points.index(p)
    tmp = idx - pos
    if tmp <= 0:
        tmp += len(points)
    return idx, tmp


def find_furthest_away_waypoint(cnt: Counter[str], points: str, pos: int) -> tuple[int, str, int]:
    tmp_max = 0
    p, idx_max = '', 0
    for k in cnt.keys():
        idx, tmp = calc_distance(k, points, pos)
        if tmp > tmp_max:
            tmp_max = tmp
            idx_max = idx
            p = k
    return idx_max, p, tmp_max


def part_1(points: str, program: str) -> int:
    pos = 0
    distance = 0
    for p in program:
        idx, tmp = calc_distance(p, points, pos)
        distance += tmp
        pos = idx
    return distance


def part_2(points: str, program: str) -> int:
    pos = 0
    distance = 0
    cnt = Counter(program)
    while len(cnt) > 0:
        pos, point, delta = find_furthest_away_waypoint(cnt, points, pos)
        distance += delta + len(points) * (cnt[point] - 1)
        del cnt[point]
    return distance


def main():
    program = input_as_str("input_02.txt")
    points = "roygbv"
    print("Part 1:", part_1(points, program))
    print("Part 2:", part_2(points, program))


if __name__ == '__main__':
    main()
