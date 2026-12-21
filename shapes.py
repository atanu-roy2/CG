import matplotlib.pyplot as plt

plt.plot([1,5],[5,5], 'r-', label = 'solid line')
plt.plot([1,8],[8,8], 'g:', label = 'dotted line')
plt.plot([1,11],[11,11], 'b--', label = 'dashed line')

plt.plot([2,6,6,2,2],[2,2,4,4,2], 'k-')

plt.plot([10,15,13,10],[2,2,4,2], 'k-')


plt.legend()
plt.grid()
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis('equal')
plt.show()