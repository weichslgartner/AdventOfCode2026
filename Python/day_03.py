from typing import Set

from aoc import get_lines, parse_grid, Point


def parse_input(lines):
    grid = parse_grid(lines, '#')
    return grid


def part_1(grid: Set[Point]):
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

    pass


def part_2(lines):
    pass


def main():
    lines = get_lines("input_03.txt")
    grid = parse_input(lines)
    print("Part 1:", part_1(grid))
    print("Part 2:", part_2(grid))


if __name__ == '__main__':
    main()
