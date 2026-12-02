def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_input(filename)

    # exactly one
    valid = 0
    for line in lines:
        policy, password = line.split(": ")
        lower, upper = policy.split(" ")[0].split("-")
        lower = int(lower)
        upper = int(upper)
        char = policy.split(" ")[1]

        if (password[lower-1] == char and password[upper-1] == char) or (password[lower-1] != char and password[upper-1] != char):
            pass
        else:
            valid += 1
            print(f"{password} is valid")

    return valid


def tests():
    ans = aoc("example.txt")
    assert ans == 1, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
