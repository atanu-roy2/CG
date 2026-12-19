import matplotlib.pyplot as plt
import math

xc=int(input("Enter center x: "))
yc=int(input("Enter center y: "))
r=int(input("Enter Radius: "))

r_squared = r * r

X=[]
Y1=[];Y2=[]
for x in range (-r, r+1):
    y_squared = r_squared - x * x

    if y_squared>=0:
        y=math.sqrt(y_squared)

        X.append(xc + x)
        Y1.append(yc + y)
        Y2.append(yc - y)

plt.plot(X,Y1,'b-')
plt.plot(X,Y2,'b-')

plt.title("DDA Circle Drawing Algorithm")
plt.xlabel("X-AXIS")
plt.ylabel("Y-AXIS")
plt.grid()
plt.show()