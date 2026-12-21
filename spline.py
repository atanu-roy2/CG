
import matplotlib.pyplot as plt
import numpy as np

# Control points
x = [1, 2, 4, 5, 7, 8]
y = [2, 5, 3, 6, 4, 2]

# Generate spline curve
from scipy.interpolate import make_interp_spline

t = np.arange(len(x))
t_new = np.linspace(0, len(x)-1, 100)

spline = make_interp_spline(t, np.column_stack((x, y)), k=3)
curve = spline(t_new)

# Plot
plt.plot(curve[:, 0], curve[:, 1], 'b')
plt.plot(x, y, 'ro--')

plt.title("B-Spline Curve")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid()
plt.show()
