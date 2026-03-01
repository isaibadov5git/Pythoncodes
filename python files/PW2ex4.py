import numpy as np

number_of_intervals = int(input('Enter number of intervals: '))
a = 0
b = 1


def function(x):
    return np.sqrt(1-x**2)


list_of_x_i = []
for i in range(number_of_intervals):
    x_i = a + (i * (b - a)) / number_of_intervals # using right-end points rule
    list_of_x_i.append(x_i)


function_values = []
for j in range(number_of_intervals):
    function_values.append(function(list_of_x_i[j]))


riemann_sum = 0
for k in range(number_of_intervals):
    riemann_sum += function_values[k] * (b - a) / number_of_intervals

area_approximation = 4 * riemann_sum
print('PI value: ')
print(area_approximation)