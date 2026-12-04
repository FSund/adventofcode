import math

def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def find_fewest_instructions(barcode):
    # colors = ["r", "o", "y", "g", "b", "v"]
    
    # no barcodes longer than 8
    # for example ??b?????
    n = len(barcode)

    # try shortest possible first, then go up from there
    # n instructions is worst case
    for length in range(1, n + 1):
        # split barcode into parts of length l
        n_parts = math.ceil(n/length)
        parts = []
        for k in range(n_parts-1):
            idx = k*length
            parts += [barcode[idx:(idx+length)]]

        # edge case for last part, can be outside barcode
        a = barcode[(n_parts-1)*length:]  # just take the rest
        to_add = length - len(a)
        a += "".join(["?"] * to_add)
        parts += [a]

        assert len(parts) == n_parts
        for part in parts:
            assert len(part) == length

        # compare each part and see if they match
        def works(parts, length):
            instructions = ["?"] * length
            for part in parts:
                for i in range(length):
                    if instructions[i] != part[i]:
                        if part[i] == "?":
                            continue

                        if instructions[i] == "?":
                            instructions[i] = part[i]
                        else:
                            return None

            return instructions

        out = works(parts, length)
        if out is not None:
            print(out)
            return len(out)

    raise RuntimeError(f"unable to solve {barcode}")


def solve(lines):
    n = 0
    for line in lines:
        n += find_fewest_instructions(line)

    return n


def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def test(barcode, solution):
    ans = solve([barcode])
    assert ans == solution, f"wrong answer: {ans} != {solution}"


def tests():
    test("bo?r?g", 6)
    test("rgbrgbrgbr", 3)
    test("?rv", 2)
    test("o??v???y", 5)
    test("??bg?v??", 4)
    test("??b?????", 1)
    test("???", 1)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
