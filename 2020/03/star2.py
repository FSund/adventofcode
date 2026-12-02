def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def count_trees(lines, right, down):
    n = len(lines)
    m = len(lines[0])
    
    pos = [0, 0]
    trees = 0
    while True:
        pos = [pos[0] + down, (pos[1] + right) % m]
        if pos[0] >= n:
            break
        if lines[pos[0]][pos[1]] == "#":
            trees += 1

    return trees


def aoc(filename):
    lines = get_input(filename)
    

    # right 3, down 1
    ans = 1
    ans *= count_trees(lines, 1, 1)
    ans *= count_trees(lines, 3, 1)
    ans *= count_trees(lines, 5, 1)
    ans *= count_trees(lines, 7, 1)
    ans *= count_trees(lines, 1, 2)

    return ans



def tests():
    ans = aoc("example.txt")
    assert ans == 336, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
