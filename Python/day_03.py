from typing import Set, List

from aoc import get_lines, parse_grid, Point


def parse_input(lines: List[str]) -> Set[Point]:
    return parse_grid(lines, '#')


def part_1(grid: Set[Point]) -> int:
    squares = 0
    while len(grid) > 0:
        corner = grid.pop()
        x_corners = set()
        y_corners = set()
        for point in grid:
            if point.x == corner.x:
                x_corners.add(point)
            if point.y == corner.y:
                y_corners.add(point)
        for point in y_corners:
            delta = point.x - corner.x
            if (Point(corner.x, corner.y + delta) in x_corners and
                    Point(point.x, point.y + delta) in grid):
                squares += 1
            if (Point(corner.x, corner.y - delta) in x_corners and
                    Point(point.x, point.y - delta) in grid):
                squares += 1
    return squares


def part_2(grid: Set[Point]) -> int:
    squares = 0
    while len(grid) > 0:
        corner = grid.pop()
        found = set()
        for point in grid:
            x_delta = point.x - corner.x
            y_delta = point.y - corner.y
            p1 = Point(corner.x - y_delta, corner.y + x_delta)
            p2 = Point(point.x - y_delta, point.y + x_delta)
            possible_square = frozenset(sorted([corner, point, p1, p2]))
            if p1 in grid and p2 in grid and possible_square not in found:
                squares += 1
                found.add(possible_square)
            p1 = Point(corner.x + y_delta, corner.y - x_delta)
            p2 = Point(point.x + y_delta, point.y - x_delta)
            possible_square = frozenset(sorted([corner, point, p1, p2]))
            if p1 in grid and p2 in grid and possible_square not in found:
                squares += 1
                found.add(possible_square)
    return squares


def main():
    lines = get_lines("input_03.txt")
    grid = parse_input(lines)
    print("Part 1:", part_1(grid.copy()))
    print("Part 2:", part_2(grid))


if __name__ == '__main__':
    main()
