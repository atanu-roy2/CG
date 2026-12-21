def rectangle():
    s = [[0]*400 for i in range(400)]
    for x in range(100, 301):
        s[100][x] = s[250][x] = 1
    for y in range(100, 251):
        s[y][100] = s[y][300] = 1
    return s

def flood_fill(s, x, y):
    stack = [(x, y)]
    while stack:
        x, y = stack.pop()
        if s[y][x] == 0:
            s[y][x] = 2
            stack += [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

def boundary_fill(s, x, y):
    stack = [(x, y)]
    while stack:
        x, y = stack.pop()
        if s[y][x] != 1 and s[y][x] != 2:
            s[y][x] = 2
            stack += [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

def show(s):
    for y in range(50, 301, 50):
        print(*s[y][50:351:50])

a = rectangle()
flood_fill(a, 150, 150)
print("Flood Fill")
show(a)

b = rectangle()
boundary_fill(b, 150, 150)
print("Boundary Fill")
show(b)