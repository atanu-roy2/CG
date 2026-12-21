
import numpy as np
import matplotlib.pyplot as plt

P0, P1, P2 = np.array([1,1]), np.array([3,5]), np.array([5,1])
u = np.linspace(0,1,100)

B = 0.5*((1-u)[:,None]**2*P0 +
         (-2*u**2+2*u+1)[:,None]*P1 +
         u[:,None]**2*P2)

plt.plot(B[:,0],B[:,1])
plt.plot(*zip(P0,P1,P2),'ro--')
plt.grid()
plt.show()
