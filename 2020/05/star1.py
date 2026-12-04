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

    return get_row(left) * 8 + get_col(right)


def aoc(filename):
    lines = get_input(filename)

    ids = []
    for line in lines:
        id = solve(line)
        ids.append(id)

    return max(ids)


def test(line, ans):
    assert solve(line) == ans, f"wrong answer: {ans}"


def tests():
    assert get_col("RLL") == 4
    assert get_row("BBFFBBF") == 102

    assert get_row("FBFBBFFRLR") == 44
    assert get_row("BFFFBBF") == 70
    test("BFFFBBFRRR", 567)
    test("FFFBBBFRRR", 119)
    test("BBFFBBFRLL", 820)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
