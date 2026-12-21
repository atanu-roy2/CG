import matplotlib.pyplot as plt

xmin, ymin = 2, 2
xmax, ymax = 8, 8

x1, y1 = 1, 4
x2, y2 = 10, 7

def region(x, y):

    code = 0

    if x < xmin:
        code = code | 1
    if x > xmax:
        code = code | 2
    if y < ymin:
        code = code | 4
    if y > ymax:
        code = code | 8

    return code


c1 = region(x1, y1)
c2 = region(x2, y2)

while True:

    if c1 == 0 and c2 == 0:
        print("Line is visible")
        break

    elif c1 & c2 != 0:
        print("Line is invisible")
        break

    else:

        if c1 != 0:
            c = c1
        else:
            c = c2

        if c & 8:
            x = x1 + (x2-x1)*(ymax-y1)/(y2-y1)
            y = ymax

        elif c & 4:
            x = x1 + (x2-x1)*(ymin-y1)/(y2-y1)
            y = ymin

        elif c & 2:
            y = y1 + (y2-y1)*(xmax-x1)/(x2-x1)
            x = xmax

        else:
            y = y1 + (y2-y1)*(xmin-x1)/(x2-x1)
            x = xmin

        if c == c1:
            x1, y1 = x, y
            c1 = region(x1, y1)
        else:
            x2, y2 = x, y
            c2 = region(x2, y2)


# Draw clipping window
plt.plot([xmin, xmax, xmax, xmin, xmin],
         [ymin, ymin, ymax, ymax, ymin])

# Draw original line
plt.plot([1, 10], [4, 7], 'r--', label="Original Line")

# Draw clipped line if visible
if c1 == 0 and c2 == 0:
    plt.plot([x1, x2], [y1, y2], 'g-o',
             label="Clipped Line")

plt.legend()
plt.grid()
plt.axis("equal")
plt.show()