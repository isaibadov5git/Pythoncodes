import matplotlib.pyplot as plt
import numpy as np
import numpy.random as rnd
fig = plt.figure()
ax = fig.add_axes([0, 0, 1, 1])

rect1 = plt.Rectangle((0,0.667),1,0.333,facecolor='#0092BC')
ax.add_patch(rect1)

rect2 = plt.Rectangle((0,0.333),1,0.334,facecolor='#E4002B')
ax.add_patch(rect2)

rect3 = plt.Rectangle((0,0),1,0.333,facecolor='#00AF66')
ax.add_patch(rect3)

circ1 = plt.Circle((0.45, 0.5), radius=0.1, facecolor='#FFFFFF')
ax.add_patch(circ1)

circ2 = plt.Circle((0.48, 0.5), radius=0.08, facecolor='#E4002B')
ax.add_patch(circ2)

points = [ [0.55, 0.54], [0.56, 0.52], [0.58, 0.53], [0.57, 0.51], [0.59, 0.5], [0.57, 0.49], [0.58, 0.46], [0.56, 0.48], [0.55, 0.46], [0.54, 0.48], [0.52, 0.46], [0.53, 0.49], [0.51, 0.5], [0.53, 0.51], [0.52, 0.53], [0.54, 0.52]]
line = plt.Polygon(points, closed=True, fill=True, edgecolor='#FFFFFF', facecolor='#FFFFFF')
ax.add_patch(line)

plt.show()