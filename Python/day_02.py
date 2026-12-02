from collections import Counter

from aoc import input_as_str


def calc_distance(p: str, points: str, pos: int) -> tuple[int, int]:
    idx = points.index(p)
    delta = idx - pos
    if delta <= 0:
        delta += len(points)
    return idx, delta


def find_furthest_away_waypoint(cnt: Counter[str], points: str, pos: int) -> tuple[int, str, int]:
    delta_max = 0
    p, idx_max = '', 0
    for k in cnt.keys():
        idx, delta = calc_distance(k, points, pos)
        if delta > delta_max:
            delta_max, idx_max, p = delta, idx, k
    return idx_max, p, delta_max


def part_1(points: str, program: str) -> int:
    pos = 0
    distance = 0
    for p in program:
        pos, delta = calc_distance(p, points, pos)
        distance += delta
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
