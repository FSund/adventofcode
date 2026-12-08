from dataclasses import dataclass
from typing import Self
import numpy as np
import matplotlib.pyplot as plt


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


@dataclass
class Thing:
    descriptions: list[str]
    position: tuple[int, int] | None = None

    # def calc_pos_from_offset(self, things):
    #     # skip if already known
    #     if self.position:
    #         return False

    #     other = self.description.split(" ")[-1]
    #     # skip of other doesn't exist
    #     if not other in things:
    #         return False

    #     # skip of other's position is not known
    #     if not things[other].position:
    #         return False
    #     other = things[other]

    #     assert self.position is None
    #     assert other.position is not None

    #     offset = self.description.split("is ")[1].split(" from ")[0]
    #     dx = int(offset.split(",")[0])
    #     dy = int(offset.split(",")[1])

    #     self.position = (
    #         other.position[0] + dx,
    #         other.position[1] + dy
    #     )
    #     # print(f"located {self.name} at {self.position}")
    #     return True

    # def calc_pos_from_offset_reversed(self, things):
    #     pass

    #     offset = self.description.split("is ")[1].split(" from ")[0]
    #     dx = int(offset.split(",")[0])
    #     dy = int(offset.split(",")[1])

    #     self.position = (
    #         other.position[0] + dx,
    #         other.position[1] + dy
    #     )
    #     # print(f"located {self.name} at {self.position}")
    #     return True

    # def calc_pos_from_between(self, things):
    #     if self.position:
    #         return False

    #     first = self.description.split("between ")[1].split(" and ")[0]
    #     second = self.description.split("between ")[1].split(" and ")[1]

    #     if not first in things:
    #         return False
    #     if not second in things:
    #         return False
    #     if not things[first].position:
    #         return False
    #     if not things[second].position:
    #         return False
    #     first = things[first]
    #     second = things[second]

    #     # calculate position

    #     x = (first.position[0] + second.position[0])/2
    #     y = (first.position[1] + second.position[1])/2

    #     self.position = (x, y)
    #     # print(f"located {self.name} at {self.position}")
    #     return True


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


def try_update_from_line(line, things):
    if "from" in line:
        # "MVSSFK is +202,-287 from PVB"
        left = line.split(" from ")[0]
        left = left.split(" is ")[0]
        right = line.split(" from ")[1]
        relation = line.split(" is ")[1].split(" from ")[0]
        return apply_from(left, right, relation, things)
    elif "between" in line:
        # "FDR is between NGWG and ST"
        center = line.split(" is ")[0]
        left = line.split(" between ")[1].split(" and ")[0]
        right = line.split(" between ")[1].split(" and ")[1]
        return apply_between(left, right, center, things)
    elif " is at " in line:
        name = line.split(" is at ")[0]
        if things[name].position:
            # already known
            return False
        else:
            pos = line.split(" is at ")[1]
            pos = tuple([int(p) for p in pos.split(",")])
            things[name].position = pos
            return True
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


def visualize(things: dict[str, Thing]):

    positions = [thing.position for thing in things.values() if thing.position]
    x, y = zip(*positions)

    fig, ax = plt.subplots()
    ax.scatter(x, y, s=10)
    ax.set_aspect("equal")
    plt.show()


def aoc(filename, target):
    lines = get_lines(filename)

    things = {}
    for line in lines:
        for name in get_all_names(line):
            if not name in things:
                things[name] = Thing(descriptions=[line])
            else:
                things[name].descriptions.append(line)
                    

    # loop through until we know <target> position
    while not things[target].position:
        found = 0
        for line in lines:
            if try_update_from_line(line, things):
                found += 1

        print(f"{found = }")
        if not found:
            visualize(things)
            print(f"found no new positions, no need to iterate further {things[target] = }")
            raise RuntimeError

    return things[target].position


def tests():
    # assert aoc("example.txt") == (10185,13797)

    assert get_all_names("MVSSFK is +202,-287 from PVB") == ["MVSSFK", "PVB"]
    assert get_all_names("JNHB is between VMN and SPWRRC") == ["JNHB", "VMN", "SPWRRC"]
    assert get_all_names("GSFV is at 11291,17816") == ["GSFV"]


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt", "X")
    print(f"answer: {ans}")
