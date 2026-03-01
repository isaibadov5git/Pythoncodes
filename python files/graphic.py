import numpy as np
import matplotlib.pyplot as plt

# Define the parabolic function
def parabola(x):
    return -0.5 * x**2 + 3 * x + 5

# Generate x values
x = np.linspace(0, 6, 100)

# Calculate y values using the parabolic function
y = parabola(x)

# Plot the parabola
plt.plot(x, y)
plt.xlabel('Horizontal Distance (x)')
plt.ylabel('Height (y)')
plt.title('Projectile Motion: Parabolic Trajectory')
plt.grid(True)
plt.show()