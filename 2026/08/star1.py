def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_lines(filename)

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1]) - 1  # subtract one to make it zero indexed
    length = int(lines[2].split(": ")[1])

    N = 0
    while len(seed) < start + length:
        seed = seed + seed[N:N+N+1][::-1]
        N += 1

    password = seed[start:start+length]

    return password


def tests():
    assert aoc("example.txt") == "dceacbed"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
