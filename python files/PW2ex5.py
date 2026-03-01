import numpy as np

a=0
b=1
n=1000

def function(x):
    return np.sqrt(1 - x**2)

def approximate_pi(n):
      
    h = (b - a) / n  
    sum_area = 0.5 * (function(a) + function(b))  #Endpoints
    
    
    for i in range(1, n):
        sum_area += function(a + i * h)
    
    return 4 * sum_area * h  


  
print('PI value: ')
print(approximate_pi(n))
