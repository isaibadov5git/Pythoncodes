import numpy as np

n = int(input("Enter a number of stones: "))  
random_stones = np.random.uniform(-1,1,(n,2))
radius = 1
def approximation_pi(inside,total):
    ratio = inside/total
    return 4*ratio

total_points = n  # n rows and 2 columns
inside_points = 0

for i in range(n):
    if random_stones[i][0]**2 + random_stones[i][1]**2 <=radius**2: # x**2 + y**2 = r**2
        inside_points+=1

print('PI value: ')
print(approximation_pi(inside_points,total_points))
