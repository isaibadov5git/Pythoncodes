import random

number = int(input("Enter a number for computer to guess (1-100): "))

while number < 1 or number > 100:
    print("Invalid input!")
    number = int(input("Please, enter a number in the given range (1-100): "))

low_bound = 1
up_bound = 100

guess = 0
computer_guess = random.randint(low_bound, up_bound)
previous_guess = None

answer = input(f"Is your number {computer_guess} (y/n)? ")

while answer.lower() != "y":
    
    if computer_guess > number:
        up_bound = computer_guess - 1
       
    elif computer_guess < number:
        low_bound = computer_guess + 1
        
    else:
        print("Please,be honest!")
        answer = input(f"Is your number {computer_guess}(y/n)?")
        continue

    
    # Generate a new guess and ensure it is different from the previous guess
    previous_guess = computer_guess
    while True:
        computer_guess = random.randint(low_bound, up_bound)
        if computer_guess != previous_guess:
            break

    
    answer = input(f"Is your number {computer_guess} (y/n)? ")
    guess += 1

guess += 1
print("----------RESULTS-----------")
print(f"Computer found the number {number} in {guess} guesses")
print("----------------------------")
