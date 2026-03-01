import matplotlib.pyplot as plt
import numpy as np
data_linear = np.arange(-6, 6)
data_squared = data_linear ** 2
# Creating a line plot with specifying x and y
plt.plot(data_linear, data_squared, '-o')
plt.show()


#more simple :

import matplotlib.pyplot as plt
import numpy as np
data_squared = np.arange(0, 6) ** 2
# Creating a line plot using only one array
plt.plot(data_squared, '-o')
plt.show()

# If only one array (pandas Series object) is specified, 
# its indices will be used for x-axis and values for y-axis.