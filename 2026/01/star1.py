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
        max_key = -1
        max_count = 0
        for key in ids:
            if ids[key] > max_count:
                max_count = ids[key]
                max_key = key

        assert ids.pop(max_key) == max_count

        three_largest.append(int(max_key))

    return three_largest[0] * three_largest[1] * three_largest[2]
    

    


def tests():
    ans = aoc("example.txt")
    print(f"example star 1: {ans}")
    assert ans == 186276, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"star 1: {ans}")
