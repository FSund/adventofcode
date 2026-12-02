def get_input(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines

def hcl_valid(hcl):
    if len(hcl) != 7:
        return False
    if hcl[0] != "#":
        return False
    for c in hcl[1:]:
        if c not in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f"]:
            return False

    return True


def is_valid(passport):
    # byr (Birth Year) - four digits; at least 1920 and at most 2002.
    # iyr (Issue Year) - four digits; at least 2010 and at most 2020.
    # eyr (Expiration Year) - four digits; at least 2020 and at most 2030.
    # hgt (Height) - a number followed by either cm or in:
    # If cm, the number must be at least 150 and at most 193.
    # If in, the number must be at least 59 and at most 76.
    # hcl (Hair Color) - a # followed by exactly six characters 0-9 or a-f.
    # ecl (Eye Color) - exactly one of: amb blu brn gry grn hzl oth.
    # pid (Passport ID) - a nine-digit number, including leading zeroes.
    # cid (Country ID) - ignored, missing or not.

    n_valid = 0
    for entry in passport:
        field, value = entry.split(":")

        if field == "byr":
            assert len(value) == 4
            year = int(value)
            if year < 1920 or year > 2002:
                return False
            n_valid += 1
        elif field == "iyr":
            assert len(value) == 4
            year = int(value)
            if year < 2010 or year > 2020:
                return False
            n_valid += 1
        elif field == "eyr":
            assert len(value) == 4
            year = int(value)
            if year < 2020 or year > 2030:
                return False
            n_valid += 1
        elif field == "hgt":
            # assert len(value) in [4, 5]
            if value[-2:] == "cm":
                h = int(value.strip("cm"))
                if h < 150 or h > 193:
                    return False
            elif value[-2:] == "in":
                h = int(value.strip("in"))
                if h < 59 or h > 76:
                    return False
            else:
                return False
            n_valid += 1
        elif field == "hcl":
            if not hcl_valid(value):
                return False
            n_valid += 1
        elif field == "ecl":
            if value not in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]:
                return False
            n_valid += 1
        elif field == "pid":
            if len(value) != 9:
                return False
            for c in value:
                try:
                    # try casting to int
                    int(c)
                except ValueError:
                    return False
            n_valid += 1
        elif field == "cid":
            pass  # ignored
        else:
            raise RuntimeError

    return n_valid >= 7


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
        n_valid += is_valid(passport)

    return n_valid


if __name__ == "__main__":    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
