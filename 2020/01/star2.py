def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_input(filename)
    # find the two entries that sum to 2020

    for line1 in lines:
        for line2 in lines:
            for line3 in lines:
                if int(line1) + int(line2) + int(line3) == 2020:
                    return int(line1) * int(line2) * int(line3)

    raise RuntimeError


def tests():
    ans = aoc("example.txt")
    assert ans == 241861950, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"{ans: }")
