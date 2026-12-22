import numpy as np
import matplotlib.pyplot as plt

P0, P1 = np.array([1,1]), np.array([2,5])
P2, P3 = np.array([4,5]), np.array([6,1])
u = np.linspace(0,1,100)

B = ((1-u)[:,None]**3*P0 +
     (3*u**3-6*u**2+4)[:,None]*P1 +
     (-3*u**3+3*u**2+3*u+1)[:,None]*P2 +
     u[:,None]**3*P3)/6

plt.plot(B[:,0],B[:,1])
plt.plot(*zip(P0,P1,P2,P3),'ro--')
plt.grid()
plt.show()