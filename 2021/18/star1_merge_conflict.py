from pathlib import Path
from collections import deque
from functools import cache


def get_input(filename):
    script_dir = Path(__file__).parent
    lines = []
    with open(script_dir / filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


class Pair:
    # def __init__(self, left, right, parent=None):
    #     self.parent = parent
    #     if left.isdigit():
    #         self.left = int(left)
    #     else:
    #         ll, rr = get_left_and_right(left)
    #         self.left = Pair(ll, rr, self)
    #     if right.isdigit():
    #         self.right = int(right)
    #     else:
    #         ll, rr = get_left_and_right(right)
    #         self.right = Pair(ll, rr, self)
    
    def __init__(self, line, parent=None):
        left, right = get_left_and_right(line)
        self.parent = parent
        if left.isdigit():
            self.left = int(left)
        else:
            self.left = Pair(left, self)
        if right.isdigit():
            self.right = int(right)
        else:
            self.right = Pair(right, self)

    def __repr__(self) -> str:
        return f"[{self.left},{self.right}]"

    @cache
    def count_parents(self) -> int:
        parent = self.parent
        count = 0
        while parent:
            count += 1
            parent = parent.parent

        return count
    
    def should_explode(self) -> bool:
        # If any pair is nested inside four pairs, the leftmost such pair explodes.
        return self.count_parents() >= 4
    
    def explode(self):
        """
        To explode a pair, the pair's left value is added to the first regular
        number to the left of the exploding pair (if any), and the pair's right
        value is added to the first regular number to the right of the exploding
        pair (if any). Exploding pairs will always consist of two regular numbers.
        Then, the entire exploding pair is replaced with the regular number 0.
        """
        assert isinstance(self.left, int) and isinstance(self.right, int)
        assert self.parent
        self.parent.add_left(self.left)
        self.parent.add_right(self.right)

        self.parent.replace_with_zero(self)

    def replace_with_zero(self, element):
        if self.left == element:
            self.left = 0
        elif self.right == element:
            self.right = 0
        else:
            raise RuntimeError("wat")

    # def explode_right(self):
    #     assert isinstance(self.right, Pair)
    #     assert isinstance(self.right.left, int) and isinstance(self.right.right, int)

    #     self.

    #     self.right = 0

    def add_left(self, number: int):
        """ Add `number` to the first regular number to the left of the exploding pair
        """
        if isinstance(self.left, int):
            # if this pair's left element is a regular number, add it
            self.left += number
        else:
            if self.parent is None:
                # don't add this number to anything if there are no regular numbers to the left 
                print(f"{self} found no regular number to the left of {number}")
                pass
            else:
                # up one level
                self.parent.add_left(number)

    def add_right(self, number: int, source):
        """ Add `number` to the first regular number to the right of the exploding pair
        """
        if isinstance(self.right, int):
            self.right += number
        else:
            if self.right != source:
                # do something smart here???
                pass
            if self.parent is None:
                print(f"{self} found no regular number to the right of {number}")
                pass
            else:
                self.parent.add_right(number)


def get_left(line):
    # find left part of pair
    assert line[0] == "["

    if line[1].isdigit():
        return line[1]
    else:
        return get_left(line[1:])

    # left = ""
    # for idx, c in line:
    #     if c == ",":
    #         # check if left half is closed
    #         pass
    #     elif c.isdigit():
            


def get_left_and_right(line):
    # all lines have an outer bracket, and a left and right part
    # [<anything>, <anything>]
    # where <anything> can be a number or more pair(s)
    assert " " not in line, "Line should have no spaces"
    left = ""
    right = ""
    for idx, c in enumerate(line):
        if c == "," and left.count("[") == left.count("]") + 1:  # plus one for the outer bracket
            right = line[idx+1:]
            return left[1:], right[:-1]
        else:
            left += c

    raise RuntimeError("Should never get here")


# def make_pairs(line):
#     parent = None
#     left, right = get_left_and_right(line)
#     while not left.isdigit():


def bfs_full_path(root):
    """Returns all nodes in level-order (left to right)"""
    if not root:
        return []
    
    path = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        # path.append(node.val) # or append the node itself
        path.append(node)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return path


def dfs_traversal(root):
    """Returns DFS traversal with node references"""
    if not root:
        return []
    
    path = []
    
    def dfs(node):
        if not node:
            return
        
        path.append(node)
        dfs(node.left)
        dfs(node.right)
    
    dfs(root)
    return path


def reductive_explode(pair: Pair):
    # use bfs to find the leftmost pair that should explode
    # then return, so we don't explode any more (start from top of reduction process)

    queue = deque([pair])
    while queue:
        node = queue.popleft()
        
        if node.should_explode():
            print(f"exploding pair {node}")
            node.explode()
            return True  # only explode first one, then start reduction from top
        
        for neighbor in [node.left, node.right]:  # left first
            if isinstance(neighbor, Pair):
                queue.append(neighbor)

    # no explosions
    return False


def reductive_split(pair: Pair):
    # use bfs to find the leftmost regular number that should be split (if it exists)

    queue = deque([pair])
    while queue:
        node = queue.popleft()
        
        if node.should_split():
            print(f"splitting pair {node}")
            node.split()
            return True  # only split first one, then start reduction from top
        
        for neighbor in [node.left, node.right]:  # left first
            if isinstance(neighbor, Pair):
                queue.append(neighbor)

    # no explosions
    return False


def reduce(pair):
    while True:
        # first check if any pair is nested inside four pairs
        # the leftmost such pair will explode
        if reductive_explode(pair):
            # start from top of reduce
            continue

        # then check if any number is 10 or greater


        # once no action applies, the snailfish number is reduced



def aoc(filename):
    lines = get_input(filename)



    return None


def tests():
    def test_reductive_explode(line, ans):    
        pair = Pair(line)
        reductive_explode(pair)
        assert f"{pair}" == ans, f"{pair} != {ans}"

    # test_reductive_explode("[[[[[9,8],1],2],3],4]", "[[[[0,9],2],3],4]")
    # test_reductive_explode("[7,[6,[5,[4,[3,2]]]]]", "[7,[6,[5,[7,0]]]]")
    # test_reductive_explode("[[6,[5,[4,[3,2]]]],1]", "[[6,[5,[7,0]]],3]")
    test_reductive_explode("[[3,[2,[1,[7,3]]]],[6,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]")
    # test_reductive_explode("[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[7,0]]]]")



    pair = Pair("[1,[2,[3,4]]]")
    pair.right.right.explode()
    assert f"{pair}" == "[1,[5,0]]"

    pair = Pair("[[3,[2,[1,[7,3]]]],[6,[5,[4,[3,2]]]]]")
    reductive_explode(pair)
    print(pair)
    assert f"{pair}" == "[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]"




    assert get_left_and_right("[1,2]") == ("1", "2")
    assert get_left_and_right("[[1,2],3]") == ("[1,2]", "3")
    assert get_left_and_right("[[1,2],[3,4]]") == ("[1,2]", "[3,4]")

    pair = Pair("[1,2]")
    assert isinstance(pair.left, int)
    assert isinstance(pair.right, int)
    

    pair = Pair("[[1,2],3]")
    assert isinstance(pair.left, Pair)
    assert isinstance(pair.right, int)
    assert f"{pair}" == "[[1,2],3]"

    pair = Pair("[[1,2],[3,4]]")
    assert isinstance(pair.left, Pair)
    assert isinstance(pair.right, Pair)
    assert not pair.should_explode()

    pair = Pair("[[[[[9,8],1],2],3],4]")
    assert isinstance(pair.left, Pair)
    assert isinstance(pair.left.left, Pair)
    assert isinstance(pair.left.left.left, Pair)
    assert isinstance(pair.left.left.left.left, Pair)
    assert isinstance(pair.left.left.left.left.left, int)
    assert pair.left.left.left.left.should_explode()
    assert not pair.left.left.left.should_explode()
    assert not pair.left.left.should_explode()
    assert not pair.left.should_explode()
    assert not pair.should_explode()
    reductive_explode(pair)
    assert f"{pair}" == "[[[[0,9],2],3],4]"

    # pair.left.left.left.left.explode()
    # assert f"{pair}" == "[[[[0,9],2],3],4]"

    pair = Pair("[7,[6,[5,[4,[3,2]]]]]")
    assert pair.right.right.right.right.should_explode()
    pair.right.right.right.right.explode()
    assert f"{pair}" == "[7,[6,[5,[7,0]]]]"


    pair = Pair("[[6,[5,[4,[3,2]]]],1]")
    print(pair)
    reductive_explode(pair)
    print(pair)
    assert f"{pair}" == "[[6,[5,[7,0]]],3]"


    

    # assert get_left("[[1,2],3]") == "[1,2]"
    # assert get_left("[1,2]") == "1"


    # ans = aoc("example.txt")
    # print(f"example: {ans}")
    # assert ans == 4140, f"wrong answer: {ans}"


if __name__ == "__main__":
    tests()
    
    # ans = aoc("input")
    # print(f"{ans = }")