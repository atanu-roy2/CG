import matplotlib.pyplot as plt

x1=int(input("Enter the value of x1 : "))
y1=int(input("\nEnter the value of y1 : "))
x2=int(input("\nEnter the value of x2 : "))
y2=int(input("\nEnter the value of y2 : "))

dx = x2 - x1
dy = y2 - y1

steps = max(abs(dx), abs(dy))

x_inc = dx / steps
y_inc = dy / steps

x = x1
y = y1

X=[]
Y=[]

for i in range(steps + 1):
    X.append(x)
    Y.append(y)
    x+=x_inc
    y+=y_inc
plt.plot(X, Y, 'r-')
plt.grid()
plt.show()