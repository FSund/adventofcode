from dataclasses import dataclass
from typing import Self


def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


@dataclass
class Thing:
    position: tuple[int, int] | None
    description: str

    def __init__(self, line):
        self.name = line.split(" ")[0]
        self.description = " ".join(line.split(" ")[1:])
        if "at" in line:
            self.position = (
                int(line.split(" at ")[1].split(",")[0]),
                int(line.split(" at ")[1].split(",")[1])
            )
        else:
            self.position = None

    def calc_pos_from_offset(self, things):
        # skip if already known
        if self.position:
            return

        
        other = self.description.split(" ")[-1]
        # skip of other doesn't exist
        if not other in things:
            return

        # skip of other's position is not known
        if not things[other].position:
            return
        other = things[other]

        assert self.position is None
        assert other.position is not None

        offset = self.description.split("is ")[1].split(" from ")[0]
        dx = int(offset.split(",")[0])
        dy = int(offset.split(",")[1])

        self.position = (
            other.position[0] + dx,
            other.position[1] + dy
        )
        # print(f"located {self.name} at {self.position}")

    def calc_pos_from_between(self, things):
        if self.position:
            return

        first = self.description.split("between ")[1].split(" and ")[0]
        second = self.description.split("between ")[1].split(" and ")[1]

        if not first in things:
            return
        if not second in things:
            return
        if not things[first].position:
            return
        if not things[second].position:
            return
        first = things[first]
        second = things[second]

        # calculate position

        x = (first.position[0] + second.position[0])/2
        y = (first.position[1] + second.position[1])/2

        self.position = (x, y)
        # print(f"located {self.name} at {self.position}")


def aoc(filename, target="SHOVEL"):
    lines = get_lines(filename)

    things = {}
    for line in lines:
        # name = line.split(" ")[0]
        # position = " ".join(line.split(" ")[1:])
        thing = Thing(line)
        things[thing.name] = thing

    # loop through until we know SHOVEL
    while not things[target].position:
        # print(things)
        for thing in things.values():
            # thing = things[name]
            if thing.position is None:
                if "from" in thing.description:
                    thing.calc_pos_from_offset(things)
                elif "between" in thing.description:
                    thing.calc_pos_from_between(things)

    return things[target].position

def tests():
    assert aoc("example.txt") == (10185,13797)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
