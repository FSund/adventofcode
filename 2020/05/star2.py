def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines

def get_row(line):
    # 0 through 127
    left = 0
    right = 128
    for c in line:
        d = right - left
        if c == "F":
            # keep lower half
            right = left + d / 2
        else:
            # keep upper half
            left = left + d / 2

        # print(f"{left = }, {right = }")

        if right - left == 1:
            return left

    raise RuntimeError


def get_col(line):
    left = 0
    right = 8
    for c in line:
        d = right - left
        if c == "L":
            # keep lower half
            right = left + d / 2
        else:
            # keep upper half
            left = left + d / 2

        # print(f"{left = }, {right = }")

        if right - left == 1:
            return left

    raise RuntimeError


def solve(line):
    # split in left and right
    # left is only F and B
    # right is only R and L

    left = ""
    right = ""
    for c in line:
        if c in ["B", "F"]:
            left += c
        else:
            right += c

    return int(get_row(left)), int(get_col(right))


def aoc(filename):
    lines = get_input(filename)

    seats = []
    for row in range(128):
        seats.append([".", ".", ".", ".", ".", ".", ".", "."])

    for line in lines:
        row, col = solve(line)

        seats[row][col] = "#"

    for row in range(10, 100):
        for col in range(8):
            if seats[row][col] == ".":
                return row * 8 + col


if __name__ == "__main__":    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
