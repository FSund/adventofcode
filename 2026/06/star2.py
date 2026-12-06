from collections import deque
from dataclasses import dataclass
import numpy as np
import matplotlib.pyplot as plt


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def find_shortest_path(graph, start, target):
    # bfs
    prev = {start: None}
    q = deque([start])
    while q:
        node = q.popleft()
        if node == target:
            # rebuild path
            path = []
            while node is not None:
                path.append(node)
                node = prev[node]

            # return endpoint
            # return path[::-1]

            # return length
            # return len(path)

            # return full path
            return path
        
        for n in graph[node]:
            if n not in prev:
                prev[n] = node
                q.append(n)
    
    # return None  # no such node reachable
    # return 0  # no such node reachable
    raise RuntimeError


def get_all_nodes_at_distance(graph, start, distance):
    nodes = []
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        d = dist[node]
        if d == distance:
            nodes.append(node)
            continue          # don't expand beyond the target depth
        for n in graph[node]:
            if n not in dist:  # first time seen = shortest distance
                dist[n] = d + 1
                q.append(n)
    return nodes

def solve(lines, light_coords, target_light_id):
    graph = {}
    for line in lines:
        node = int(line.split("-")[0])
        if node not in graph:
            graph[node] = set()
        neighbors = [int(n) for n in line.split("-")[1].split(",")]
        for neighbor in neighbors:
            graph[node].add(neighbor)
            if neighbor not in graph:
                graph[neighbor] = set()
            graph[neighbor].add(node)


    # print(f"1 to 2: dx = {light_coords[1][0] - light_coords[2][0]} dy = {light_coords[1][1] - light_coords[2][1]}")

    # shortest path (in the graph) between two points limits all nodes on the
    # path to lie in the (x1, y1), (x2, y2) square
    # what only the position is know for one of the points??


    map = np.zeros([100, 100], int)

    nodes = []
    possible_coordinates = [[], [], []]
    for idx, light in enumerate(light_coords):
        x, y = light_coords[light]
        map[x, y] += 5

        # find distance from target to light with known coordinates
        distance = len(find_shortest_path(graph, light, target_light_id))
        distance -= 1  # subtract start of path
        print(f"{distance = }")

        # get all nodes at that distance from light
        n = get_all_nodes_at_distance(graph, light, distance)
        # print(sorted(n))
        nodes.append(n)

        for dx in range(-distance, distance+1):
            for dy in range(-distance, distance+1):
                # check manhattan distance
                if abs(dx) + abs(dy) == distance:  # noqa: SIM102
                    if 0 <= x+dx < 100 and 0 <= y+dy < 100:
                        map[x+dx, y+dy] += (idx+1)**2
                        possible_coordinates[idx].append((x+dx, y+dy))

        # find_shortest_path(graph, l[0], target_light_id)
        # find_shortest_path(graph, l[1], target_light_id)
        # find_shortest_path(graph, l[2], target_light_id)

    # print(set(nodes[0]).intersection(set(nodes[1])))
    # print(set(nodes[1]).intersection(set(nodes[2])))

    # n01 = set(nodes[0]).intersection(set(nodes[1]))
    # n012 = n01.intersection(set(nodes[2]))

    possible = set(possible_coordinates[0]).intersection(set(possible_coordinates[1]))
    possible = possible.intersection(set(possible_coordinates[2]))
    print(f"{possible = }")

    # print(n012)

    # fig, ax = plt.subplots()
    # ax.imshow(map)
    # ax.grid(True)
    # ax.set_aspect("equal")
    # plt.show()


    # start in a corner and arrange the lights on a grid
    # they make up a perfect square....
    node = None
    for node, neighbors in graph:
        if len(neighbors) == 2:
            break
    assert node is not None

    print(f"Found corner to start on: {node = }")

    grid = []

    return (0, 0)


def aoc(filename, light_coords, light_id):
    lines = get_lines(filename)
    return solve(lines, light_coords, light_id)


def tests():
    # light with id 7 should end up at coordinates (12,22)
    assert aoc("example.txt", {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7) == (12,22)


if __name__ == "__main__":
    # tests()
    
    ans = aoc("input.txt", {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)
    print(f"answer: {ans}")


    # 28,47 incorrect
    # 41,60 incorrect
    # 29,47 incorrect
    # 41,59 incorrect
    # 35,53