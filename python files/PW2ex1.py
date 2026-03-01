import numpy as np

def function(x):
    return 3*(x**2) + 2*x + 1

def derivative_function(x):
    return 6*x + 2

n = int(input('Enter number of intervals: '))

a = 0
b = 1
delta_t = (b-a) / n

approimation = (function(5+delta_t) - function(5))/delta_t

print(f"Approximation: {approimation}")
print(f"Derivative of function : {derivative_function(5)}")







