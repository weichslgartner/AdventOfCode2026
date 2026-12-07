import enum
from collections import defaultdict
from dataclasses import dataclass

from aoc import Point, extract_all_ints, get_lines
from z3 import Int, IntNumRef, Solver, sat


class Location(enum.Enum):
    BETWEEN = 0
    FROM = 1
    AT = 2


@dataclass
class Node:
    source: str
    location: Location
    point: Point | None
    dest: str
    add_dest: str


def parse_input(lines: list[str]) -> dict[str, list[Node]]:
    loc_dict = defaultdict(list)
    for line in lines:
        loc, inst = line.split(" is ", maxsplit=1)
        loc = loc.strip()
        ints = extract_all_ints(inst)
        tokens = inst.split()
        if "from" in inst:
            p = Point(ints[0], ints[1])
            node = Node(
                source=loc,
                location=Location.FROM,
                point=p,
                dest=tokens[-1],
                add_dest="",
            )
            loc_dict[loc].append(node)
        elif "at" in inst:
            p = Point(ints[0], ints[1])
            node = Node(source=loc, location=Location.AT, point=p, dest="", add_dest="")
            loc_dict[loc].append(node)
        elif "between" in inst:
            node = Node(
                source=loc,
                location=Location.BETWEEN,
                point=None,
                dest=tokens[1],
                add_dest=tokens[-1],
            )
            loc_dict[loc].append(node)

    return loc_dict


def search(loc_dict: dict[str, list[Node]], node: Node, solved: dict[str, Point]) -> Point | None:
    if node.location == Location.AT:
        return node.point
    elif node.location == Location.BETWEEN:
        if node.dest not in loc_dict:
            print(f"Could not find {node.dest}")
            return None
        for n in loc_dict[node.dest]:
            p1 = search(loc_dict, n, solved)
            if p1 is not None:
                break
        else:
            print(f"Could not find a valid point for {node.dest}")
            return None

        if node.add_dest not in loc_dict:
            print(f"Could not find {node.add_dest}")
            return None
        for n in loc_dict[node.add_dest]:
            p2 = search(loc_dict, n, solved)
            if p2 is not None:
                break
        else:
            # print(f"Could not find a valid point for {node.add_dest}")
            return None
        solved[node.source] = Point((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
        return Point((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
    else:  # FROM
        p = None
        for n in loc_dict[node.dest]:
            p = search(loc_dict, n, solved)
            delta = node.point
            if p is not None and delta is not None:
                solved[node.source] = Point(p.x + delta.x, p.y + delta.y)
                return Point(p.x + delta.x, p.y + delta.y)
        print(f"Could not find a valid point for {node.dest}")
        return None
        # return Point(p.x+delta.x, p.y+delta.y)


def part_1(loc_dict: dict[str, list[Node]]) -> Point | None:
    return search(loc_dict, loc_dict["SHOVEL"][0], {})


def part_2_bak(loc_dict: dict[str, list[Node]]) -> None:
    solved = {}
    search(loc_dict, loc_dict["SHOVEL"][0], solved)
    for loc in list(loc_dict.keys()):
        for node in loc_dict[loc]:
            search(loc_dict, node, solved)
    search(loc_dict, loc_dict["X"][0], solved)
    print("Solved locations:", solved)
    return None


def part_2(loc_dict: dict[str, list[Node]]) -> str | None:
    ints = {}
    s = Solver()
    for v_list in loc_dict.values():
        for v in v_list:
            if v.location == Location.AT:
                if f"{v.source}.x" not in ints:
                    ints[f"{v.source}.x"] = Int(f"{v.source}.x")
                    ints[f"{v.source}.y"] = Int(f"{v.source}.y")
                s.add(ints[f"{v.source}.x"] == v.point.x)
                s.add(ints[f"{v.source}.y"] == v.point.y)
            elif v.location == Location.BETWEEN:
                if f"{v.source}.x" not in ints:
                    ints[f"{v.source}.x"] = Int(f"{v.source}.x")
                    ints[f"{v.source}.y"] = Int(f"{v.source}.y")
                if f"{v.dest}.x" not in ints:
                    ints[f"{v.dest}.x"] = Int(f"{v.dest}.x")
                    ints[f"{v.dest}.y"] = Int(f"{v.dest}.y")
                if f"{v.add_dest}.x" not in ints:
                    ints[f"{v.add_dest}.x"] = Int(f"{v.add_dest}.x")
                    ints[f"{v.add_dest}.y"] = Int(f"{v.add_dest}.y")
                s.add(
                    ints[f"{v.source}.x"]
                    == (ints[f"{v.dest}.x"] + ints[f"{v.add_dest}.x"]) / 2
                )
                s.add(
                    ints[f"{v.source}.y"]
                    == (ints[f"{v.dest}.y"] + ints[f"{v.add_dest}.y"]) / 2
                )
            elif v.location == Location.FROM:
                if f"{v.source}.x" not in ints:
                    ints[f"{v.source}.x"] = Int(f"{v.source}.x")
                    ints[f"{v.source}.y"] = Int(f"{v.source}.y")
                if f"{v.dest}.x" not in ints:
                    ints[f"{v.dest}.x"] = Int(f"{v.dest}.x")
                    ints[f"{v.dest}.y"] = Int(f"{v.dest}.y")

                s.add(ints[f"{v.source}.x"] == ints[f"{v.dest}.x"] + v.point.x)
                s.add(ints[f"{v.source}.y"] == ints[f"{v.dest}.y"] + v.point.y)

    if s.check() == sat:
        model = s.model()
        x = model.eval(ints["X.x"], model_completion=True)
        y = model.eval(ints["X.y"], model_completion=True)
        if not isinstance(x, IntNumRef) or not isinstance(y, IntNumRef):
            raise ValueError("X coordinates are not integers")

        return f"{x.as_long()},{y.as_long()}"
    else:
        print("No integer solution exists.")
    return None


def main():
    lines = get_lines("input_07.txt")
    lines = parse_input(lines)
    print("Part 1:", part_1(lines))
    print("Part 2:", part_2(lines))


if __name__ == "__main__":
    main()
