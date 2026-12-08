from collections import deque
from dataclasses import dataclass
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt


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


def find_shortest_distance(graph, start, target):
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
            return len(path) - 1  # subtract start node
        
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


def nodes_on_shortest_paths(graph, start, goal):
    """graph: dict mapping node -> iterable of neighbours (unweighted)"""
    dist = {start: 0}
    parents = {start: []}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node == goal:
            break  # all parents of goal are already recorded
        for nb in graph.get(node, ()):
            if nb not in dist:                  # first time seen
                dist[nb] = dist[node] + 1
                parents[nb] = [node]
                queue.append(nb)
            elif dist[nb] == dist[node] + 1:    # another equally short way in
                parents[nb].append(node)

    if goal not in dist:
        return set()

    # Walk back from goal through all parents
    result = {goal}
    stack = [goal]
    while stack:
        for p in parents[stack.pop()]:
            if p not in result:
                result.add(p)
                stack.append(p)
    return result


def triangulate(graph, known, target_node):
    # triangulate the target node using the known coordinates
    nodes = []
    possible_coordinates = []
    for idx, light in enumerate(known):
        x, y = known[light]

        possible_coordinates.append([])

        # find distance from target to light with known coordinates
        distance = find_shortest_distance(graph, light, target_node)

        # get all nodes at that distance from light
        border_nodes = get_all_nodes_at_distance(graph, light, distance)
        nodes.append(border_nodes)

        for dx in range(-distance, distance+1):
            for dy in range(-distance, distance+1):
                # check manhattan distance
                if abs(dx) + abs(dy) == distance:  # noqa: SIM102
                    if 0 <= x+dx < 100 and 0 <= y+dy < 100:
                        possible_coordinates[idx].append((x+dx, y+dy))

    # intersect the lists
    result = set(possible_coordinates[0])
    for p in possible_coordinates[1:]:
        s = set(p)
        result = result.intersection(s)

    return result


def find_corners(graph, known_light_positions):
    # ids of corners
    corner_ids = []
    for node, neighbors in graph.items():
        if len(neighbors) == 2:
            corner_ids.append(node)
    assert len(corner_ids) == 4

    # dimensions
    # N = round(sqrt(len(graph)))
    # print(f"{N = }")

    # triangulate from corners?
    # don't know position of corners, only id's
    # so triangulate corners first?
    position_options = {}
    for corner in corner_ids:
        c_opt = triangulate(graph, known_light_positions, corner)

        # for c in c_opt:
        #     map[c[0], c[1]] += 10

        position_options[corner] = c_opt

    # try all combinations of corners, see which makes a square?
    def argmins(xs):
        m = min(xs)
        idxs = [i for i, x in enumerate(xs) if x == m]
        return idxs
    
    def argmaxs(xs):
        m = max(xs)
        idxs = [i for i, x in enumerate(xs) if x == m]            # all: [1, 3]
        return idxs
    
    def is_square(p0, p1, p2, p3):
        positions = [p0, p1, p2, p3]
        x = [p[0] for p in positions]
        y = [p[1] for p in positions]

        x_min_idx = argmins(x)
        y_min_idx = argmins(y)
        if len(x_min_idx) != 2:
            return False
        if len(y_min_idx) != 2:
            return False

        x_max_idx = argmaxs(x)
        y_max_idx = argmaxs(y)
        if len(x_max_idx) != 2 or len(y_max_idx) != 2:  # noqa: SIM103
            return False
        
        return True

    def area(p0, p1, p2, p3):
        positions = [p0, p1, p2, p3]
        x = [p[0] for p in positions]
        y = [p[1] for p in positions]
        x_min_idx = argmins(x)
        y_min_idx = argmins(y)
        x_max_idx = argmaxs(x)
        y_max_idx = argmaxs(y)

        assert len(x_min_idx) == len(y_min_idx) == len(x_max_idx) == len(y_max_idx) == 2

        dx = positions[x_max_idx[0]][0] - positions[x_min_idx[0]][0] + 1
        dy = positions[y_max_idx[0]][1] - positions[y_min_idx[0]][1] + 1

        return dx*dy

    for c0 in position_options[corner_ids[0]]:
        for c1 in position_options[corner_ids[1]]:
            for c2 in position_options[corner_ids[2]]:
                for c3 in position_options[corner_ids[3]]:
                    if is_square(c0, c1, c2, c3):
                        # print(f"is_square: {sorted((c0, c1, c2, c3))}, area = {area(c0, c1, c2, c3)}")

                        # check correct size
                        if area(c0, c1, c2, c3) == len(graph):
                            print(f"found correct corners: {c0, c1, c2 , c3}")
                            return {
                                corner_ids[0]: c0,
                                corner_ids[1]: c1,
                                corner_ids[2]: c2,
                                corner_ids[3]: c3,
                            }



def solve(lines, light_coords, target_light_id):
    graph = {}
    for line in lines:
        intersection = int(line.split("-")[0])
        if intersection not in graph:
            graph[intersection] = set()
        neighbors = [int(n) for n in line.split("-")[1].split(",")]
        for neighbor in neighbors:
            graph[intersection].add(neighbor)
            if neighbor not in graph:
                graph[neighbor] = set()
            graph[neighbor].add(intersection)

    if False:
        # triangulate the target using the known light coordinates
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
            intersection = get_all_nodes_at_distance(graph, light, distance)
            # print(sorted(n))
            nodes.append(intersection)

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

        fig, ax = plt.subplots()
        ax.imshow(map)
        ax.grid(True)
        ax.set_aspect("equal")
        plt.show()


    # triangulate target using the 3 known lights
    print(f"possible: {triangulate(graph, light_coords, target_light_id)}")

    # find corners using triangulation and rules
    # - square grid of lights
    # - size is known from length of graph (dimension is sqrt(len(grahp)))
    corners = find_corners(graph, light_coords)

    # triangulate from corners to the target
    print(f"possible: {triangulate(graph, corners, target_light_id)}")






    if False:
        # find all nodes on shortest path between 3 pairs of lights with known positions
        # the intersection between them should be a single node, which we can fix the position of
        known = list(light_coords.keys())
        n01 = nodes_on_shortest_paths(graph, known[0], known[1])
        n12 = nodes_on_shortest_paths(graph, known[1], known[2])
        n02 = nodes_on_shortest_paths(graph, known[0], known[2])
        intersection = set(n01).intersection(set(n12))
        intersection = intersection.intersection(set(n02))
        assert len(intersection) == 1

        # find the position of intersection
        p0 = light_coords[known[0]]
        p1 = light_coords[known[1]]
        p2 = light_coords[known[2]]

        c0 = (p0[0], p1[1])
        c1 = (p1[0], p0[1])

        # check which is closer to third known light
        def get_distance(p0, p1):
            # manhattan distance
            return abs(p0[0] - p1[0]) + abs(p0[1] - p1[1])

        pos = c0
        if get_distance(c1, p2) < get_distance(c0, p2):
            pos = c1

        # position of the intersection node is pos
        print(f"{pos = }")



    fig, ax = plt.subplots()
    ax.imshow(map)
    ax.grid(True)
    ax.set_aspect("equal")
    plt.show()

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