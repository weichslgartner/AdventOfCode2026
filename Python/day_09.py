from aoc import Point, get_lines, parse_grid_to_dict, get_neighbours_4


def parse_input(lines):
    grid = parse_grid_to_dict(lines, symbols="F7LJ#-|")
    return grid, Point(x=len(lines[0])-1, y=len(lines)-1) 

def calc_cost(grid) -> int:
    cost = 0
    for p, v in grid.items():
        pos_cost = 1 + (p.y) + p.x*1000
        if v == "|":
            cost += 2*pos_cost
        elif v == "-":
            cost += 3*pos_cost
        elif v == "F":
            cost += 5*pos_cost
        elif v == "7":
            cost += 7*pos_cost
        elif v == "L":
            cost += 11*pos_cost
        elif v == "J":
            cost += 13*pos_cost
    return cost



def from_left(grid, p: Point,max_point: Point) -> bool:
    if p.x < 0:
        return False
    return grid.get(Point(p.x - 1, p.y), ".") in "F-L"

def from_above(grid, p: Point,max_point: Point) -> bool:
    if p.y < 0:
        return False
    return grid.get(Point(p.x, p.y - 1), ".") in "F|7"

def from_right(grid, p: Point,max_point: Point) -> bool:
    if p.x > max_point.x:
        return False
    return grid.get(Point(p.x + 1, p.y), ".") in "J-7"

def from_below(grid, p: Point,max_point: Point) -> bool:
    if p.y > max_point.y:
        return False
    return grid.get(Point(p.x, p.y + 1), ".") in "L|J"

def part_1(grid, max_point) -> int:
    grid[Point(0, 0)] = "F"
    grid[Point(max_point.x, max_point.y)] = "J"
    grid[Point(0, max_point.y)] = "L"
    grid[Point(max_point.x, 0)] = "7"
    changed = True
    while changed:
        changed = False
        for y in range(max_point.y + 1):
            for x in range(max_point.x + 1):
                if grid.get(Point(x, y), ".") == ".":
                    if from_left(grid, Point(x, y), max_point) and from_right(grid, Point(x, y), max_point):
                    
                            grid[Point(x, y)] = "-"
                            changed = True
                    elif from_above(grid, Point(x, y), max_point) and from_below(grid, Point(x, y), max_point):
                            grid[Point(x, y)] = "|"
                            changed = True
                    elif not from_left(grid, Point(x, y), max_point) and not from_below(grid, Point(x, y), max_point):
                            grid[Point(x, y)] = "L"
                            changed = True
                            
                    

    print(grid,max_point)
    for y in range(max_point.y + 1):
        for x in range(max_point.x + 1):
            print(grid.get(Point(x, y), "."), end="")
        print()
    return calc_cost(grid)


def part_2(grid) -> int:
    #print(grid)
    return 0


def main():
    print(calc_cost(parse_input(get_lines("input_09_test.txt"))[0]))
    lines = get_lines("input_09_test.txt")
    grid, max_point = parse_input(lines)
    print("Part 1:", part_1(grid, max_point))
    print("Part 2:", part_2(grid))


if __name__ == '__main__':
    main()
