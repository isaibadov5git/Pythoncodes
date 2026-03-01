import numpy as np
import matplotlib.pyplot as plt
t = None
def x(t):
    return 50*np.sin(0.1 * np.pi * t)

def y(t):
    return 50*np.sin(0.2 * np.pi * t)


def a_x(t):
    return -0.5 * (np.pi ** 2) * np.sin(0.1 * np.pi * t)

def a_y(t):
    return -2 * (np.pi ** 2) * np.sin(0.2 * np.pi * t)

t = np.linspace(0,20,100)

noise = np.random.normal(loc=5,scale=1,size=y(t).shape)
plt.subplot(2,2,1)
plt.plot(x(t),y(t),label = 'position functions')
plt.plot(x(t),y(t) + noise,label = 'noise position')
plt.legend()

noise1= np.random.normal(loc=5,scale=1,size=a_x(t).shape)  # loc --> mean value
noise2= np.random.normal(loc=5,scale=1,size=a_y(t).shape)  # scale --> SD

plt.subplot(2,2,2)
plt.plot(t,a_x(t),label = "a_x(t)")
plt.plot(t,a_y(t),label = "a_y(t)")
plt.plot(t,a_x(t) + noise1,label = "noise function of a_x(t)")
plt.plot(t,a_y(t) + noise2,label = "noise function of a_y(t)")
plt.legend()

noise3 = np.random.normal(loc=0.1,scale=1,size=y(t).shape)

plt.subplot(2,2,3)
plt.plot(x(t),y(t),label = 'position functions')
plt.plot(x(t),y(t) + noise3,label = 'noise position')
plt.legend()

noise4= np.random.normal(loc=0.1,scale=1,size=a_x(t).shape)
noise5= np.random.normal(loc=0.1,scale=1,size=a_y(t).shape)

plt.subplot(2,2,4)
plt.plot(t,a_x(t),label = "a_x(t)")
plt.plot(t,a_y(t),label = "a_y(t)")
plt.plot(t,a_x(t) + noise4,label = "noise function of a_x(t)")
plt.plot(t,a_y(t) + noise5,label = "noise function of a_y(t)")
plt.legend()

plt.show()



