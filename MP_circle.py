import matplotlib.pyplot as plt

r = 10
x = 0
y = r
p = 1 - r

while x <= y:
    plt.plot(x, y, 'ro')
    plt.plot(-x, y, 'ro')
    plt.plot(x, -y, 'ro')
    plt.plot(-x, -y, 'ro')
    plt.plot(y, x, 'ro')
    plt.plot(-y, x, 'ro')
    plt.plot(y, -x, 'ro')
    plt.plot(-y, -x, 'ro')

    x += 1

    if p < 0:
        p += 2 * x + 1
    else:
        y -= 1
        p += 2 * (x - y) + 1

plt.axis('equal')
plt.grid()
plt.show()