import sympy as sp


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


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

    unknowns = list(syms.values())
    # linsolve returns FiniteSet(Tuple(...)); use .args since it's typed
    (values,) = sp.linsolve(equations, unknowns).args
    sol = dict(zip(unknowns, values.args))
    x = sol[syms[f"{target}_x"]]
    y = sol[syms[f"{target}_y"]]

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
