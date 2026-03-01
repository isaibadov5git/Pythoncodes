import math
import random
number_pi = round(math.pi,5)
print(number_pi)

guesses= None
set_of_guesses = {}
list_ = []
while True:
    random_number = round(random.uniform(3,4),5)
    list_.append(random_number)
    
    if random_number == number_pi:
        break

set_of_guesses = set(list_)
guesses = len(set_of_guesses)
print(random_number)
print(f"Number of guesses: {guesses}")
