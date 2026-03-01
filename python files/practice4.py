import random

number = int(input("Enter a number for computer to guess(1-100): "))

while number < 1 or number > 100:
    print("Invalid input!")
    number = int(input("Please,enter a number in a given range(1-100): "))

low_bound = 1
up_bound = 100


computer_guess = random.randint(low_bound,up_bound)
guess = 0
answer = ""
answer = input(f"Is your number {computer_guess}(y/n)?")
while not answer == "y":
    guess = guess + 1
    if computer_guess > number:
        up_bound = computer_guess
        computer_guess = random.randint(low_bound,up_bound)
        answer = input(f"Is your number {computer_guess}(y/n)?")
        
        
    elif computer_guess < number:
        low_bound = computer_guess
        computer_guess = random.randint(low_bound,up_bound)
        answer = input(f"Is your number {computer_guess}(y/n)?")
   
        
    else :
        print("Please,be honest!")
        answer = input(f"Is your number {computer_guess}(y/n)?")


print("----------RESULTS-----------")
print(f"Computer found a number {number} in {guess} guesses")
print("----------------------------")
