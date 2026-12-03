def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def count_squares(i, j, map):
    n_squares = 0
    n = len(map)
    for d in range(1, n):  # check all sizes
        i1 = i + d
        j1 = j + d
        if i1 >= n or j1 >= n:
            continue
        if map[i][j] == "#" and map[i1][j] == "#" and map[i][j1] == "#" and map[i1][j1] == "#":
            n_squares += 1

    return n_squares

def solve(lines):
    n_squares = 0
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            if lines[i][j] == "#":
                n_squares += count_squares(i, j, lines)

    return n_squares
    

def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def test(input, solution):
    lines = []
    for line in input.split("\n"):
        if line == "":
            continue
        lines.append(line.strip("\n"))

    ans = solve(lines)
    assert ans == solution, f"wrong answer: {ans} != {solution}"


EXAMPLE_1 = \
"""
#...#
.....
.....
.....
#...#
"""


def tests():
    test(EXAMPLE_1, 1)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
