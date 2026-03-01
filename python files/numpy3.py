import numpy as np
# Generating a random number
random_number = np.random.rand()
print(random_number)
print('-' * 56)
# Generating a random 1D array with 5 elements
random_array = np.random.rand(5)
print(random_array)
print('-' * 56)
# Generating a random 2D array (matrix) of shape 4x3
random_matrix = np.random.rand(4, 3)
print(random_matrix)


# Generating a random integer from 0 to 3 exclusive
random_integer = np.random.randint(3)
print(random_integer)
print('-' * 10)
# Generating a 1D array of random integers in [0, 5) with 4 elements
random_int_array = np.random.randint(5, size=4)
print(random_int_array)
print('-' * 10)
# Generating a 1D array of random integers in [2, 5) with 4 elements
random_int_array_2 = np.random.randint(2, 5, size=4)
print(random_int_array_2)
print('-' * 10)
# Generating a random 2D array of random integers in [1, 6) of shape 4x2
random_int_matrix = np.random.randint(1, 6, size=(4, 2))
print(random_int_matrix)