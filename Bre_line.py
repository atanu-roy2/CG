import matplotlib.pyplot as plt

x1=int(input("Enter the value of x1 : "))
y1=int(input("\nEnter the value of y1 : "))
x2=int(input("\nEnter the value of x2 : "))
y2=int(input("\nEnter the value of y2 : "))


dx = x2 - x1
dy = y2 - y1

p = 2 * dy - dx

x, y = x1, y1

X = []
Y = []

for i in range(dx + 1):
    X.append(x)
    Y.append(y)

    if p >= 0:
        y += 1
        p += 2 * (dy - dx)
    else:
        p += 2 * dy

    x += 1

plt.plot(X, Y, 'r-')
plt.grid()
plt.show()