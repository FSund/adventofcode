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
        if i + d >= n or j + d >= n:
            continue

        # start at regular square, then iterate through all rotations
        for idx in range(d):
            i0 = i
            j0 = j + idx

            i1 = i + idx
            j1 = j + d

            i2 = i + d
            j2 = j + d - idx

            i3 = i + d - idx
            j3 = j

            if map[i0][j0] == "#" and map[i1][j1] == "#" and map[i2][j2] == "#" and map[i3][j3] == "#":
                n_squares += 1

    return n_squares

def solve(lines):
    n_squares = 0
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            # brute force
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


EXAMPLE = \
"""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""


def tests():
    test(EXAMPLE, 6)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
