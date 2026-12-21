
# Boundary Fill Algorithm

width = 10
height = 10

boundary = 1
fill = 2
background = 0

# Create a blank screen
screen = [[background for i in range(width)]
          for j in range(height)]

# Draw rectangular boundary
for x in range(2, 8):
    screen[2][x] = boundary
    screen[7][x] = boundary

for y in range(2, 8):
    screen[y][2] = boundary
    screen[y][7] = boundary

# Boundary Fill Function
def boundary_fill(x, y):
    if (x < 0 or x >= width or
        y < 0 or y >= height):
        return

    if screen[y][x] != boundary and screen[y][x] != fill:
        screen[y][x] = fill

        boundary_fill(x+1, y)
        boundary_fill(x-1, y)
        boundary_fill(x, y+1)
        boundary_fill(x, y-1)

# Start filling
boundary_fill(3, 3)

# Display output
for row in screen:
    print(" ".join(map(str, row)))
