import sys
from collections import defaultdict, deque
from sys import maxsize
from typing import Any, Counter

from aoc import get_lines, extract_all_ints


def parse_input(lines):
    graph = defaultdict(list)
    for line in lines:
        src, dst = line.split('-', maxsplit=1)
        src,dst = int(src),extract_all_ints(dst)
        graph[src] += dst
        for d in dst:
            graph[d].append(src)
    print(min(graph.keys()), max(graph.keys()))
    return graph


def bfs(graph, start, edges):
    current_set, next_set = set(), set()
    dist = 0
    visited = set()
    current_set.add(start)
    while len(current_set) > 0:
      #  print(len(queue), len(visited))
        next_set = set()
        for current in current_set:
            for u in graph[current]:
                if u not in visited:
                    visited.add(u)
                    next_set.add(u)
        if len(next_set & edges) == 4:
            return True
        if len(next_set & edges) > 0:
            return False
        current_set,next_set = next_set,current_set




    return False

def get_next_unsolved(dist_map, graph):
    for y in graph.keys():
        if -1 in dist_map[y][1:]:
            print(dist_map[y][1:])
            return y
    return None



def part_1(graph):
    edges = set()
    corners = set()
    inner = []
    for g in graph.keys():
        if len(graph[g])==2:
            corners.add(g)
        elif len(graph[g])==3:
            edges.add(g)
        else:
            inner.append(g)
    for g in inner:
        if bfs(graph, g, edges):
            return g



   # print(dist_map)
    return 0



def part_2(lines):
    pass


def main():
    lines = get_lines("input_06.txt")
    grid = parse_input(lines)
    cnt = Counter()
    for id in grid.keys():
        cnt[len(grid[id])] += 1
    print(cnt)
    print(sorted(grid.keys()))
    print("Part 1:", part_1(grid))
    print("Part 2:", part_2(lines))


if __name__ == '__main__':
    main()
