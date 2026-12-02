def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_input(filename)
    n = len(lines)
    m = len(lines[0])

    # right 3, down 1
    pos = [0, 0]
    trees = 0
    while True:
        pos = [pos[0] + 1, (pos[1] + 3) % m]
        if pos[0] == n:
            break
        if lines[pos[0]][pos[1]] == "#":
            trees += 1

    return trees



def tests():
    ans = aoc("example.txt")
    assert ans == 7, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
