import matplotlib.pyplot as plt

r = 10
x = 0
y = r
p = 3 - 2 * r

while x <= y:
    plt.plot(x, y, 'ro')
    plt.plot(-x, y, 'ro')
    plt.plot(x, -y, 'ro')
    plt.plot(-x, -y, 'ro')
    plt.plot(y, x, 'ro')
    plt.plot(-y, x, 'ro')
    plt.plot(y, -x, 'ro')
    plt.plot(-y, -x, 'ro')

    if p < 0:
        p = p + 4 * x + 6
    else:
        p = p + 4 * (x - y) + 10
        y -= 1

    x += 1

plt.axis('equal')
plt.grid()
plt.show()