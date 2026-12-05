def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines

def zero(display):
    return display == "0"

def to_int(display):
    assert isinstance(display, str)
    return int(display)

def to_display(value):
    assert isinstance(value, int)
    return f"{value}"

def mult(display, value):
    if zero(display):
        return display
    else:
        return to_display(to_int(display) * int(value))


def div(display, value):
    # When pressed, divides the displayed value by A, rounded down
    if zero(display):
        return display
    else:
        return to_display(int(to_int(display) // int(value)))


# caching??
def press_button(display, button):
    if "*" in button:
        return mult(display, button[2])
    elif "/" in button:
        return div(display, button[2])
    elif "->" in button:
        return display.replace(button[1], button[4])
    elif "oct" in button:
        return f"{oct(int(display))}"[2:]
    elif "bksp" in button:
        if len(display) > 1:
            return display[:-1]
        else:
            # backspace with only 1 number always becomes zero
            return "0"
    elif len(button) == 3:
        # append
        if zero(display):
            return button[1]
        else:
            return display + button[1]
    else:
        raise RuntimeError(f"Invalid button: {button}")


def solve(line):
    buttons = line.split(" ")

    # every number that they can reach with at most three button presses
    displays = set()
    for b1 in buttons:
        for b2 in buttons:
            for b3 in buttons:
                # store display as string
                display = "0"
                display = press_button(display, b1)
                display = press_button(display, b2)
                display = press_button(display, b3)
                displays.add("".join(display))  # one long string

    return sum([int(disp) for disp in set(displays)])


def aoc(filename):
    lines = get_lines(filename)
    return solve(lines[0])


def test(line, solution):
    ans = solve(line)
    assert ans == solution, f"wrong answer: {ans} != {solution}"


def tests():
    test("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
