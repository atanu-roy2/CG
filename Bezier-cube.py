
import numpy as np
import matplotlib.pyplot as plt

P0, P1 = np.array([1,1]), np.array([2,5])
P2, P3 = np.array([4,5]), np.array([6,1])
t = np.linspace(0,1,100)

B = ((1-t)[:,None]**3*P0 + 3*t[:,None]*(1-t)[:,None]**2*P1 + 3*t[:,None]**2*(1-t)[:,None]*P2 + t[:,None]**3*P3)

plt.plot(B[:,0],B[:,1])
plt.plot(*zip(P0,P1,P2,P3),'ro--')
plt.grid()
plt.show()
