def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def find_distance(position, current, target):
    waypoints = "roygbvroygbvroygbv"
    # we are somewhere in roygbvroygbvroygbv...
    # we have taken total_steps steps to get here - can use this to find local index
    local_idx = position % 6
    assert waypoints[local_idx] == current
    # count steps until target
    steps = 0
    while True:
        local_idx += 1
        steps += 1
        if waypoints[local_idx] == target:
            return steps


def solve(lines):
    # waypoints are
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
    # (roygbv repeated)

    # the robot "program" is the input

    current = "r"  # always start at r
    position = 0
    for target in lines[0]:
        position += find_distance(position, current, target)
        current = target

    return position
    

def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def test(input, solution):
    ans = solve(input)
    assert ans == solution, f"wrong answer: {ans} != {solution}"


def tests():
    test(["obbvb"], 16)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
