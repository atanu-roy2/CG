
import matplotlib.pyplot as plt

# Control points
P0 = (1, 1)
P1 = (2, 5)
P2 = (5, 5)
P3 = (6, 1)

x = []
y = []

# Bézier curve calculation
for i in range(101):
    t = i / 100

    a = (1-t)**3
    b = 3*t*(1-t)**2
    c = 3*t**2*(1-t)
    d = t**3

    X = a*P0[0] + b*P1[0] + c*P2[0] + d*P3[0]
    Y = a*P0[1] + b*P1[1] + c*P2[1] + d*P3[1]

    x.append(X)
    y.append(Y)

# Plot curve
plt.plot(x, y, 'b')
plt.plot([P0[0], P1[0], P2[0], P3[0]],
         [P0[1], P1[1], P2[1], P3[1]], 'ro--')

plt.title("Cubic Bezier Curve")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid()
plt.show()
