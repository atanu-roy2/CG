
import numpy as np
import matplotlib.pyplot as plt

P0, P1, P2 = np.array([1,1]), np.array([3,5]), np.array([5,1])
t = np.linspace(0,1,100)

B = (1-t)[:,None]**2*P0 + 2*t[:,None]*(1-t)[:,None]*P1 + t[:,None]**2*P2

plt.plot(B[:,0],B[:,1])
plt.plot(*zip(P0,P1,P2),'ro--')
plt.grid()
plt.show()
