import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*(x**2) + 2*x + 1

x = np.linspace(0, 10, 100)  
h = x[1] - x[0]  

y = f(x)

dy_dx = np.diff(y) / h  

x_mid = (x[:-1] + x[1:]) / 2  

plt.plot(x, y, label='3*(x**2) + 2*x + 1')
plt.plot(x_mid, dy_dx, label="derivative of 3*(x**2) + 2*x + 1")
plt.legend()
plt.show()
