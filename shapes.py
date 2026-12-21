
import matplotlib.pyplot as plt

def dda(x1, y1, x2, y2, style):
    dx = x2-x1
    dy = y2-y1
    n = max(abs(dx), abs(dy))

    xinc = dx/n
    yinc = dy/n
    x, y = x1, y1

    X, Y = [], []

    for i in range(n+1):
        X.append(round(x))
        Y.append(round(y))
        x += xinc
        y += yinc

    plt.plot(X, Y, style, linewidth=2)

# Different lines
dda(5, 30, 15, 30, '-')
dda(5, 27, 15, 27, '--')
dda(5, 24, 15, 24, ':')

# Rectangle
dda(8, 12, 22, 12, '-')
dda(22, 12, 22, 20, '-')
dda(22, 20, 8, 20, '-')
dda(8, 20, 8, 12, '-')

# Triangle
dda(15, 2, 22, 10, '-')
dda(22, 10, 29, 2, '-')
dda(29, 2, 15, 2, '-')

plt.axis('equal')
plt.grid()
plt.show()
