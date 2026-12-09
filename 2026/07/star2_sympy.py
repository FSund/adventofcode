from dataclasses import dataclass
from typing import Self
import numpy as np
import matplotlib.pyplot as plt
# from sympy import solve
# from sympy import Symbol, symbols
import sympy as sp


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


@dataclass
class Node:
    descriptions: list[str]
    position: tuple[int, int] | None = None


def apply_from(first, second, relation, things) -> bool:
    # <left> is <relation> from <right>
    dx = int(relation.split(",")[0])
    dy = int(relation.split(",")[1])
    if things[first].position and not things[second].position:
        # update right
        x = things[first].position[0] - dx
        y =  things[first].position[1] - dy
        things[second].position = (x, y)
        return True
    elif not things[first].position and things[second].position:
        # update left
        x = things[second].position[0] + dx
        y =  things[second].position[1] + dy
        things[first].position = (x, y)
        return True
    else:
        # both unknown, can't update anything
        return False


def calc_center(left, right, things):
    x = (things[left].position[0] + things[right].position[0])/2
    y = (things[left].position[1] + things[right].position[1])/2
    return (x, y)


def calc_left(right, center, things):
    x = 2*(things[center].position[0] - things[right].position[0])
    y = 2*(things[center].position[1] - things[right].position[1])
    return (x, y)


def calc_right(left, center, things):
    x = 2*(things[center].position[0] - things[left].position[0])
    y = 2*(things[center].position[1] - things[left].position[1])
    return (x, y)


def apply_between(left, right, center, things):
    if not things[center].position and things[left].position and things[right].position:
        things[center].position = calc_center(left, right, things)
        return True
    elif things[center].position and not things[left].position and things[right].position:
        things[left].position = calc_left(right, center, things)
        return True
    elif things[center].position and things[left].position and not things[right].position:
        things[right].position = calc_right(left, center, things)
        return True
    else:
        # two or more unknown, can't update anything
        return False


def get_equations_from_line(line, syms):
    if "from" in line:
        # "MVSSFK is +202,-287 from PVB"
        left = line.split(" from ")[0]
        left = left.split(" is ")[0]
        right = line.split(" from ")[1]
        relation = line.split(" is ")[1].split(" from ")[0]

        left_x = syms[f"{left}_x"]
        left_y = syms[f"{left}_y"]
        right_x = syms[f"{right}_x"]
        right_y = syms[f"{right}_y"]
        
        # <left> = <right> + relation
        # =>  <left> - <right> - relation = 0
        eq_x = left_x - right_x - int(relation.split(",")[0])
        eq_y = left_y - right_y - int(relation.split(",")[1])

        return [eq_x, eq_y]
    
    elif "between" in line:
        # "FDR is between NGWG and ST"
        center = line.split(" is ")[0]
        left = line.split(" between ")[1].split(" and ")[0]
        right = line.split(" between ")[1].split(" and ")[1]

        left_x = syms[f"{left}_x"]
        left_y = syms[f"{left}_y"]
        right_x = syms[f"{right}_x"]
        right_y = syms[f"{right}_y"]
        center_x = syms[f"{center}_x"]
        center_y = syms[f"{center}_y"]
        
        # <center> = (<left> + <right>)/2
        # =>  <center> - (<left> + <right>)/2 = 0
        eq_x = center_x - (left_x + right_x) / 2
        eq_y = center_y - (left_y + right_y) / 2

        return [eq_x, eq_y]

    elif " is at " in line:
        name = line.split(" is at ")[0]
        name_x = syms[f"{name}_x"]
        name_y = syms[f"{name}_y"]
        eq_x = name_x - int(line.split(" is at ")[1].split(",")[0])
        eq_y = name_y - int(line.split(" is at ")[1].split(",")[1])

        return [eq_x, eq_y]

    else:
        raise RuntimeError


def get_all_names(line):
    names = []
    if "from" in line:
        # "MVSSFK is +202,-287 from PVB"
        left = line.split(" from ")[0]
        left = left.split(" is ")[0]
        names.append(left)

        right = line.split(" from ")[1]
        names.append(right)
    elif "between" in line:
        # "FDR is between NGWG and ST"
        left = line.split(" is ")[0]
        names.append(left)

        center = line.split(" between ")[1].split(" and ")[0]
        right = line.split(" between ")[1].split(" and ")[1]
        names.append(center)
        names.append(right)
    elif "is at" in line:
        names.append(line.split(" is at ")[0])

    return names


def visualize(things: dict[str, Node]):

    positions = [thing.position for thing in things.values() if thing.position]
    x, y = zip(*positions)

    fig, ax = plt.subplots()
    ax.scatter(x, y, s=10)
    ax.set_aspect("equal")
    plt.show()


def aoc(filename, target):
    lines = get_lines(filename)

    names = set()
    for line in lines:
        for name in get_all_names(line):
            names.add(f"{name}_x")
            names.add(f"{name}_y")

    syms = {n: sp.Symbol(n) for n in names}

    equations = []
    for line in lines:
        equations += get_equations_from_line(line, syms)

    sol = sp.solve(equations, list(syms.values()), dict=True)
    x = sol[0][syms[f"{target}_x"]]
    y = sol[0][syms[f"{target}_y"]]
    return (x, y)


def tests():
    assert aoc("example.txt", "SHOVEL") == (10185,13797)

    assert get_all_names("MVSSFK is +202,-287 from PVB") == ["MVSSFK", "PVB"]
    assert get_all_names("JNHB is between VMN and SPWRRC") == ["JNHB", "VMN", "SPWRRC"]
    assert get_all_names("GSFV is at 11291,17816") == ["GSFV"]


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt", "X")
    print(f"answer: {ans}")
