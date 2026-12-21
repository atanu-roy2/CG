
import numpy as np
import matplotlib.pyplot as plt

P0, P1, P2 = np.array([4,6]), np.array([11,16]), np.array([19,7])
t = np.linspace(0,1,100)

B = (1-t)[:,None]**2*P0 + 2*t[:,None]*(1-t)[:,None]*P1 + t[:,None]**2*P2

plt.plot(B[:,0],B[:,1])
plt.plot(*zip(P0,P1,P2),'ro--')
plt.grid()
plt.show()
