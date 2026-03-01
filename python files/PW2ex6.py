import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*(x**2) + 2*x + 1

x = np.linspace(0, 10, 100)  
y = f(x)

h = x[1] - x[0]

cumulative_integral = np.cumsum(y) * h

plt.plot(x, y, label='3x^2 + 2x + 1')
plt.plot(x, cumulative_integral, label='Cumulative integral')
plt.legend()
plt.show()

print(f"Approximate integral of 3x^2 + 2x + 1: {cumulative_integral[-1]}")
