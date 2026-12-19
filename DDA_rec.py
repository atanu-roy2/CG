import matplotlib.pyplot as plt

def DDA(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    X = []
    Y = []

    for i in range(steps + 1):
        X.append(x)
        Y.append(y)

        x += x_inc
        y += y_inc

    plt.plot(X, Y, 'b-')


# Rectangle coordinates
x1, y1 = 2, 2
x2, y2 = 8, 2
x3, y3 = 8, 6
x4, y4 = 2, 6

# Draw four sides using DDA
DDA(x1, y1, x2, y2)
DDA(x2, y2, x3, y3)
DDA(x3, y3, x4, y4)
DDA(x4, y4, x1, y1)

plt.title("Rectangle using DDA Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis('equal')
plt.grid()
plt.show()