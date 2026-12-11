def get_lines(filename):
    lines = []
    with open(filename) as file:
        for line in file:
            lines.append(line.strip("\n"))

    return lines


def aoc(filename):
    lines = get_lines(filename)
    return solve(lines)


def connect_left(i, j, board, n):
    if j == 0:  # at edge
        return False

    jj = j - 1 
    while jj >= 0:
        if board[i][jj] in ["F", "L", "-"]:
            return True
        elif board[i][jj] in ["#", "|", "J", "7"]:
            return False
        jj -= 1

    return False

def connect_right(i, j, board, n):
    if j == n - 1:  # at edge
        return False

    jj = j + 1 
    while jj < n:
        if board[i][jj] in ["7", "J", "-"]:
            return True
        elif board[i][jj] in ["#", "|", "L", "F"]:
            return False
        jj += 1

    return False


def connect_above(i, j, board, n):
    if i == 0:  # at edge
        return False

    ii = i - 1
    while ii >= 0:
        if board[ii][j] in ["F", "7", "|"]:
            return True
        elif board[ii][j] in ["#", "-", "L", "J"]:
            return False
        ii -= 1

    return False


def connect_below(i, j, board, n):
    if i == n - 1:  # at edge
        return False

    ii = i + 1
    while ii < n:
        if board[ii][j] in ["L", "J", "|"]:
            return True
        elif board[ii][j] in ["#", "-", "F", "7"]:
            return False
        ii += 1

    return False


def get_connections(i, j, board, n):
    return connect_left(i, j, board, n), connect_right(i, j, board, n), connect_above(i, j, board, n), connect_below(i, j, board, n)


def check_pos(i, j, board, n):
    assert board[i][j] == "."
    left, right, above, below = get_connections(i, j, board, n)

    if sum([left, right, above, below]) > 2:
        raise RuntimeError
    elif sum([left, right, above, below]) == 0:
        return False
    elif sum([left, right, above, below]) == 1:
        return False

    if above and right:
        board[i][j] = "L"
    elif above and left:
        board[i][j] = "J"
    elif below and right:
        board[i][j] = "F"
    elif below and left:
        board[i][j] = "7"

    return True

def solve(lines):
    board = [list(line) for line in lines]  # make list of lists
    n = len(board)

    new = True
    while new:
        new = 0
        for i in range(n):
            for j in range(n):
                if board[i][j] == ".":
                    new += check_pos(i, j, board, n)


    print(board)



TINY = """
F-7
|#|
L-J
"""


def tests():
    assert aoc("example.txt") == "1853455"


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
