from collections import deque


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def find_shortest_path_to_edge(start, graph):
    # bfs
    prev = {start: None}
    q = deque([start])
    while q:
        node = q.popleft()
        if len(graph[node]) <= 3:  # assume we have reached the edge of the graph if it has 3 or less neighbors
            # rebuild path
            path = []
            while node is not None:
                path.append(node)
                node = prev[node]
            # return path[::-1]
            return len(path)
        for n in graph[node]:
            if n not in prev:
                prev[n] = node
                q.append(n)
    # return None  # no such node reachable
    return 0  # no such node reachable


def solve(lines):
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

    # the light in the middle of the grid is the one furthest from all ends
    # do a bfs to find shortest path to end/edge for all nodes?

    center = None
    max_distance = 0
    for node in graph:
        distance = find_shortest_path_to_edge(node, graph)
        if distance > max_distance:
            center = node
            max_distance = distance

    return center


def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def tests():
    assert aoc("example.txt") == 6


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
