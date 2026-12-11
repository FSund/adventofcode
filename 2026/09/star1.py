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
    # while jj >= 0:
    if board[i][jj] == ".":
        pass
    elif board[i][jj] in ["F", "L", "-"]:
        return True
    elif board[i][jj] in ["#", "|", "J", "7"]:
        return False
        # jj -= 1

    return False

def connect_right(i, j, board, n):
    if j == n - 1:  # at edge
        return False

    jj = j + 1 
    # while jj < n:
    if board[i][jj] == ".":
        pass
    elif board[i][jj] in ["7", "J", "-"]:
        return True
    elif board[i][jj] in ["#", "|", "L", "F"]:
        return False
        # jj += 1

    return False


def connect_above(i, j, board, n):
    if i == 0:  # at edge
        return False

    ii = i - 1
    # while ii >= 0:
    if board[ii][j] == ".":
        pass
    elif board[ii][j] in ["F", "7", "|"]:
        return True
    elif board[ii][j] in ["#", "-", "L", "J"]:
        return False
        # ii -= 1

    return False


def connect_below(i, j, board, n):
    if i == n - 1:  # at edge
        return False

    ii = i + 1
    # while ii < n:
    if board[ii][j] == ".":
        pass
    elif board[ii][j] in ["L", "J", "|"]:
        return True
    elif board[ii][j] in ["#", "-", "F", "7"]:
        return False
        # ii += 1

    return False


def get_connections(i, j, board, n):
    return connect_left(i, j, board, n), connect_right(i, j, board, n), connect_above(i, j, board, n), connect_below(i, j, board, n)


def get_blockages(i, j, board, n):
    left = blocked_left(i, j, board, n)
    right = blocked_right(i, j, board, n)
    above = blocked_above(i, j, board, n)
    below = blocked_below(i, j, board, n)

    return left, right, above, below


def blocked_left(i, j, board, n):
    ii = i
    jj = j-1
    if jj < 0:
        return True
    if board[ii][jj] == ".":
        return False  # not blocked
    elif board[ii][jj] in ["#", "J", "7", "|"]:
        return True  # blocked
    else:
        return False  # not blocked

def blocked_right(i, j, board, n):
    ii = i
    jj = j+1
    if jj >= n:
        return True
    if board[ii][jj] == ".":
        return False  # not blocked
    elif board[ii][jj] in ["#", "F", "L", "|"]:
        return True  # blocked
    else:
        return False  # not blocked

def blocked_above(i, j, board, n):
    ii = i-1
    jj = j
    if ii < 0:
        return True
    if board[ii][jj] == ".":
        return False  # not blocked
    elif board[ii][jj] in ["#", "L", "J", "-"]:
        return True  # blocked
    else:
        return False  # not blocked

def blocked_below(i, j, board, n):
    ii = i+1
    jj = j
    if ii >= n:
        return True
    if board[ii][jj] == ".":
        return False  # not blocked
    elif board[ii][jj] in ["#", "F", "7", "-"]:
        return True  # blocked
    else:
        return False  # not blocked

def check_connections(i, j, board, n):
    left, right, above, below = get_connections(i, j, board, n)
    total = sum([left, right, above, below])
    if total == 2:
        if above and right:
            board[i][j] = "L"
            return True
        elif above and left:
            board[i][j] = "J"
            return True
        elif below and right:
            board[i][j] = "F"
            return True
        elif below and left:
            board[i][j] = "7"
            return True
        elif left and right:
            board[i][j] = "-"
            return True
        elif above and below:
            board[i][j] = "|"
            return True
        else:
            raise RuntimeError
    else:
        return False

def check_blocked(i, j, board, n):
    left, right, above, below = get_blockages(i, j, board, n)
    total = sum([left, right, above, below])
    if total == 2:
        if above and below:
            board[i][j] = "-"
            return True
        elif left and right:
            board[i][j] = "|"
            return True
        elif left and above:
            board[i][j] = "F"
            return True
        elif left and below:
            board[i][j] = "L"
            return True
        elif right and above:
            board[i][j] = "7"
            return True
        elif right and below:
            board[i][j] = "J"
            return True
        else:
            raise RuntimeError
    else:
        return False

def check_pos(i, j, board, n):
    assert board[i][j] == "."

    # all dots are missing traces
    # - so they can't be #
    # but we can't fill in all with the rules from star 1

    # ! traces always connect in _exactly_ 2 directions

    if check_connections(i, j, board, n):
        return True
    elif check_blocked(i, j, board, n):
        return True
    else:
        return False


def vis(board):
    for line in board:
        print(line)


def get_print_time(board, n):
    # | takes 2 microseconds to print.
    # - takes 3 microseconds to print.
    # F takes 5 microseconds to print.
    # 7 takes 7 microseconds to print.
    # L takes 11 microseconds to print.
    # J takes 13 microseconds to print.

    part_time = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
        "#": 0,
    }

    time = 0
    for i in range(n):
        for j in range(n):
            time += part_time[board[i][j]]*(1 + i + 1000*j)

    return time


def fill_board(board, n):
    new = True
    while new:
        new = 0
        for i in range(n):
            for j in range(n):
                if board[i][j] == ".":
                    new += check_pos(i, j, board, n)


def solve(lines):
    board = [list(line) for line in lines]  # make list of lists
    n = len(board)

    fill_board(board, n)

    vis(board)
    return get_print_time(board, n)



TINY = """F-7
|#|
L-J
"""

def test_tiny():
    board = [
        [".", ".", ".",],
        [".", "#", ".",],
        [".", ".", ".",],
    ]
    fill_board(board, 3)
    assert get_print_time(board, 3) == 50104
    

MEDIUM = """...#..
......
F...F.
L..7..
......
...#.."""

def test_medium():
    lines = []
    for line in MEDIUM.split("\n"):
        lines.append(line.strip("\n"))
    board = [list(line) for line in lines]  # make list of lists
    # vis(board)
    # assert solve(lines) == 290521

    fill_board(board, len(board))

    # vis(board)
    assert get_print_time(board, len(board)) == 290521

def test_example(lines, correct):
    ans = solve(lines)
    assert ans == correct, f"{ans} != {correct}"


def tests():
    test_medium()

    
    board = [
        [".", ".", ".",],
        [".", ".", ".",],
        [".", ".", ".",],
    ]
    # assert check_connections(0, 0, board, 3) == False
    # left, right, above, below = get_blockages(0, 0, board, 3)
    # assert left == True
    # assert right == False
    # assert above == True
    # assert below == False
    # assert check_blocked(0, 0, board, 3) == True
    assert check_pos(0, 0, board, 3) == True
    assert check_pos(0, 2, board, 3) == True
    assert check_pos(2, 0, board, 3) == True
    assert check_pos(2, 2, board, 3) == True

    test_tiny()
    test_example(get_lines("example.txt"), 1853455)


if __name__ == "__main__":
    tests()
    
    ans = aoc("input.txt")
    print(f"answer: {ans}")
