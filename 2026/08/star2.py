def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename, add=0):
    lines = get_lines(filename)

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1]) - 1  # subtract one to make it zero indexed
    start += add
    length = int(lines[2].split(": ")[1])

    N = 0
    while N < start:
        seed = seed + seed[:N+1][::-1]
        seed = seed[1:]  # remove first, because it will never be used again
        N += 1
        print(f"{N = }, {len(seed) = }")

    password = seed[:length]

    return password


def tests():
    assert aoc("input.txt") == "pdtcsgcmgdtcmwpd"
    assert aoc("example.txt") == "dceacbed"


if __name__ == "__main__":
    tests()

    raise RuntimeError("This does not work yet, too slow, out of memory")
    ans = aoc("input.txt", 100000000000000)
    print(f"answer: {ans}")


