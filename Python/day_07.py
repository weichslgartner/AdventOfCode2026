import enum
from collections import defaultdict

from aoc import get_lines, extract_all_ints, Point


class Location(enum.Enum):
    BETWEEN = 0
    FROM = 1
    AT = 2


def parse_input(lines):
    loc_dict = defaultdict(list)
    for line in lines:
        loc, inst = line.split("is", maxsplit=1)
        loc = loc.strip()
        ints = extract_all_ints(inst)
        tokens = inst.split()
        if "from" in inst:
            p = Point(ints[0], ints[1])
            loc_dict[loc].append((Location.FROM, p, tokens[-1]))
        elif "at" in inst:
            p = Point(ints[0], ints[1])
            loc_dict[loc].append((Location.AT, p))
        elif "between" in inst:
            loc_dict[loc].append((Location.BETWEEN, tokens[1],tokens[-1]))

    #    print(loc, inst)
   # print(loc_dict)
    return loc_dict

def search(loc_dict, node):
    print(node)
    if node[0] == Location.AT:
        return node[1]
    elif node[0] == Location.BETWEEN:
        if node[1] not in loc_dict:
            print(f"Could not find {node[1]}")
            return Point(0, 0)
        p1 = search(loc_dict, loc_dict[node[1]][0])
        if node[2] not in loc_dict:
            print(f"Could not find {node[2]}")
            return Point(0, 0)
        p2 = search(loc_dict, loc_dict[node[2]][0])
        return Point((p1.x+p2.x) // 2, (p1.y+p2.y) // 2)
    else: #FROM
        if node[2] not in loc_dict:
            print(f"Could not find {node[2]}")
            return Point(0, 0)
        p = search(loc_dict, loc_dict[node[2]][0])
        delta = node[1]
        return Point(p.x+delta.x, p.y+delta.y)


def part_1(loc_dict):
    return search(loc_dict, loc_dict["SHOVEL"][0])


def part_2(loc_dict):
    return search(loc_dict, loc_dict["X"][0])


def main():
    lines = get_lines("input_07.txt")
    lines = parse_input(lines)
    print("Part 1:", part_1(lines))
    print("Part 2:", part_2(lines))


if __name__ == '__main__':
    main()
