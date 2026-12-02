def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_input(filename)

    # Count the number of valid passports - those that have all required fields. 
    # Treat cid as optional. In your batch file, how many passports are valid?


    passports = []
    passport = []
    for line in lines:
        # start new passport if line is empty (just a newline, which gets stripped in get_input)
        if line == "":
            passports.append(passport)
            passport = []
        else:
            fields = line.split(" ")
            for field in fields:
                passport.append(field)
    passports.append(passport)

    n_valid = 0
    for passport in passports:
        n_required_fields = 0
        for field in passport:
            if field[:3] == "cid":
                pass
            else:
                n_required_fields += 1
        if n_required_fields >= 7:
            n_valid += 1

    return n_valid


def tests():
    ans = aoc("example.txt")
    assert ans == 2, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
