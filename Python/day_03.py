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


def part_2(grid):
    squares = 0
    while len(grid) > 0:
        corner = grid.pop()
        found = set()
        for point in grid:
            x_delta = point.x - corner.x
            y_delta = point.y - corner.y
           # print(x_delta, y_delta)
            p1 = Point(corner.x - y_delta, corner.y + x_delta)
            p2 = Point(point.x - y_delta, point.y + x_delta)
           # print(f"Have {corner} and {point} need {p1} and {p2}")
            if p1 in grid and p2 in grid and not (p1 in found or p2 in found):
                squares += 1
                found.add(p1)
                found.add(p2)
            p1 = Point(corner.x + y_delta, corner.y - x_delta)
            p2 = Point(point.x + y_delta, point.y - x_delta)
          #  print(f"Have {corner} and {point} need {p1} and {p2}")
            if p1 in grid and p2 in grid and not (p1 in found or p2 in found):
                squares += 1
                found.add(p1)
                found.add(p2)

    return squares



def main():
    lines = get_lines("input_03.txt")
    grid = parse_input(lines)
    print("Part 1:", part_1(grid.copy()))
    print("Part 2:", part_2(grid))


if __name__ == '__main__':
    main()
