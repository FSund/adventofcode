

n = 13

map = []
for i in range(n):
    map.append(["."]*n)

i = 6
j = 6
d = 5
map[i][j] = "#"
map[i][j+d] = "#"
map[i+d][j] = "#"
map[i+d][j+d] = "#"

def print_map(map):
    for i in range(n):
        print(map[i])

# n_squares = 0
n = len(map)
for d in range(1, n):  # check all sizes
    if i + d >= n or j + d >= n:
        continue

    # start at regular square, then iterate through all rotations
    for idx in range(d):
        i0 = i
        j0 = j + idx

        i1 = i + idx
        j1 = j + d

        i2 = i + d
        j2 = j + d - idx

        i3 = i + d - idx
        j3 = j

        map[i0][j0] = f"{idx}"
        map[i1][j1] = f"{idx}"
        map[i2][j2] = f"{idx}"
        map[i3][j3] = f"{idx}"

        print_map(map)