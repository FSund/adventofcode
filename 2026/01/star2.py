from collections import defaultdict


def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_input(filename)
    ids = defaultdict(int)
    for id in lines:
        ids[id] += 1

    three_largest = []
    for i in range(3):
        min_key = -1
        min_count = 999999
        for key in ids:
            if ids[key] < min_count:
                min_count = ids[key]
                min_key = key

        assert ids.pop(min_key) == min_count

        three_largest.append(int(min_key))

    return three_largest[0] * three_largest[1] * three_largest[2]
    

    


def tests():
    ans = aoc("example.txt")
    print(f"example: {ans}")
    assert ans == 193050, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"ans: {ans}")
