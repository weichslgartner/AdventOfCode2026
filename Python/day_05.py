from collections import deque
from enum import Enum
from typing import List, Set

from aoc import input_as_str, extract_all_ints


class Operation(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCT = 5
    BACKSPACE = 6


Op = tuple[Operation, *tuple[int, ...]]


def parse_input(line: str) -> List[Op]:
    ops = []
    for token in line.split(' '):
        op = Operation.APPEND
        if '*' in token:
            op = Operation.MULTIPLY
        elif '/' in token:
            op = Operation.DIVIDE
        elif '>' in token:
            op = Operation.REPLACE
        elif 'oct' in token:
            op = Operation.OCT
        elif 'bksp' in token:
            op = Operation.BACKSPACE
        ops.append((op, *extract_all_ints(token)))
    return ops


def calc_ops(current: int, op: Op) -> int:
    kind, *args = op
    if kind == Operation.APPEND:
        result = current * 10 + args[0]
    elif kind == Operation.MULTIPLY:
        result = current * args[0]
    elif kind == Operation.DIVIDE:
        result = current // args[0]
    elif kind == Operation.REPLACE:
        result = int(str(current).replace(str(args[0]), str(args[1])))
    elif kind == Operation.OCT:
        result = int(f"{current:o}")
    elif kind == Operation.BACKSPACE:
        result = current // 10
    if result > 9999:
        return current
    return result


def dfs(current: int, ops, depth: int, results: Set[int]):
    if depth == 0:
        return
    for op in ops:
        c = calc_ops(current, op)
        if not (c in results):
            results.add(c)
        dfs(c, ops, depth - 1, results)


def bfs(current: int, ops: List[Op]) -> Set[int]:
    queue = deque()
    results = set()
    queue.append(current)
    while len(queue) > 0:
        current = queue.popleft()
        for op in ops:
            c = calc_ops(current, op)
            if not (c in results):
                queue.append(c)
                results.add(c)
    return results


def part_1(ops: List[Op]) -> int:
    results = set()
    dfs(0, ops, 3, results)
    return sum(results)


def part_2(ops):
    return sum(bfs(0, ops))


def main():
    lines = input_as_str("input_05.txt")
    ops = parse_input(lines)
    print("Part 1:", part_1(ops))
    print("Part 2:", part_2(ops))


if __name__ == '__main__':
    main()
