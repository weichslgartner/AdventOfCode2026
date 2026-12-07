
from collections import defaultdict, deque

from aoc import get_lines, extract_all_ints, Point


def solve_2_grid_manhattan(points, distances, search_margin=300):

    x1, y1 = points[0].x, points[0].y
    x2, y2 = points[1].x, points[1].y
    x3, y3 = points[2].x, points[2].y
    # Define a bounding box around the two points
    min_x, max_x = min(x1, x2) - search_margin, max(x1, x2) + search_margin
    min_y, max_y = min(y1, y2) - search_margin, max(y1, y2) + search_margin

    solutions = []
    for x in range(min_x, max_x):
        for y in range(min_y, max_y):
            d1 = abs(x - x1) + abs(y - y1)
            d2 = abs(x - x2) + abs(y - y2)
            d3 = abs(x - x3) + abs(y - y3)
            if d1 > 0 and d1==distances[0] and d2==distances[1] and d3==distances[2]:
                solutions.append(Point(x,y))
    print(len(solutions))
    return solutions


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


def is_middle(graph, start, edges):
    current_set, next_set = set(), set()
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

def get_distance(graph, start, dest):
    current_set, next_set = set(), set()
    visited = {start}
    current_set.add(start)
    dist = 0
    while len(current_set) > 0:
      #  print(len(queue), len(visited))
        next_set = set()
        for current in current_set:
            for u in graph[current]:
                if u == dest:
                    return dist + 1
                if u not in visited:
                    visited.add(u)
                    next_set.add(u)
        dist += 1
        current_set,next_set = next_set,current_set
    return 0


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
    print(corners)
    for g in inner:
        if is_middle(graph, g, edges):
            return g
    return 0

def part_2(graph,coordinates):
    edges = set()
    corners = set()
    all_nodes = set(graph.keys())
    inner = []
    for g in graph.keys():
        if len(graph[g])==2:
            corners.add(g)
        elif len(graph[g])==3:
            edges.add(g)
        else:
            inner.append(g)
    print(corners)
    current = corners.pop()
    full_grid = {Point(0,0): current}
    queue = deque([current,(0,0),0])
    while len(queue) > 0:
        current, point, dist = queue.popleft()
        for n in graph[current]:
            full_grid[n]







def part_2_bak(graph,coordinates):
    a = get_distance(graph,1,2026)
    b = get_distance(graph, 2, 2026)
    c = get_distance(graph, 3, 2026)
    d = get_distance(graph, 1, 3)
    print(coordinates.values(),[a,b,c])
    #d = math.sqrt((coordinates[2].x - coordinates[1].x)**2 + (coordinates[2].y - coordinates[1].y)**2)
    p = solve_2_grid_manhattan(list(coordinates.values()),[a,b,c])
  #  print(a,b,c,d)
   # print(d)
    return 0#f"{p.x},{p.y}"



def main():
    lines = get_lines("input_06.txt")
    graph = parse_input(lines)
    coordinates = {1: Point(11,20), 2: Point(10,22), 3: Point(12,20)}
   # coordinates = {1: Point(47,30), 2: Point(29,59), 3: Point(56,35)}
    print("Part 1:", part_1(graph))
    print(len(graph[2026]))
    print("Part 2:", part_2(graph,coordinates))


if __name__ == '__main__':
    main()
