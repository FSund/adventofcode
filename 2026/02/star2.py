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


def find_total_distance(program):
    # waypoints are
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
    # (roygbv repeated)

    # the robot "program" is the input

    current = "r"  # always start at r
    position = 0
    for target in program:
        position += find_distance(position, current, target)
        current = target

    return position


def solve(lines):
    # we just need to sort the program, starting with all r's, then v's etc. (roygbv reversed)

    program = lines[0]
    sorted_program = []
    for w in reversed("oygbvr"):  # skip first r in waypoints (since we start at r), but add r at the end
        for w2 in program:
            if w2 == w:
                sorted_program.append(w)

    return find_total_distance(sorted_program)
        
    

def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def test(input, solution):
    ans = solve(input)
    assert ans == solution, f"wrong answer: {ans} != {solution}"


def tests():
    test(["rybryb"], 32)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
