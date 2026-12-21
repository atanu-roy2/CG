
# Flood Fill and Boundary Fill

def draw_rectangle():
    a = [[0 for x in range(41)] for y in range(31)]

    for x in range(10, 31):
        a[10][x] = 1
        a[25][x] = 1

    for y in range(10, 26):
        a[y][10] = 1
        a[y][30] = 1

    return a


# Flood Fill Algorithm
def flood_fill(a, x, y):
    stack = [(x, y)]

    while stack:
        x, y = stack.pop()

        if a[y][x] == 0:
            a[y][x] = 2

            stack.extend([
                (x+1, y), (x-1, y),
                (x, y+1), (x, y-1)
            ])


# Boundary Fill Algorithm
def boundary_fill(a, x, y):
    stack = [(x, y)]

    while stack:
        x, y = stack.pop()

        if a[y][x] != 1 and a[y][x] != 2:
            a[y][x] = 2

            stack.extend([
                (x+1, y), (x-1, y),
                (x, y+1), (x, y-1)
            ])


# Flood Fill
a = draw_rectangle()
flood_fill(a, 15, 15)

print("FLOOD FILL")
for row in a[10:26]:
    print(" ".join(map(str, row[10:31])))


# Boundary Fill
a = draw_rectangle()
boundary_fill(a, 15, 15)

print("\nBOUNDARY FILL")
for row in a[10:26]:
    print(" ".join(map(str, row[10:31])))
