import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*(x**2) + 2*x + 1

x = np.linspace(0, 10, 100)  
y = f(x)

dy_dx = np.gradient(y, x)

plt.plot(x, y, label='3x^2 + 2x + 1')
plt.plot(x, dy_dx, label="Numerical derivative of 3x^2 + 2x + 1")
plt.legend()
plt.show()
