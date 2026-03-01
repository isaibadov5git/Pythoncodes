import random
number  = random.randint(1,100)
guess = (input("Enter your guess between 1 and 100: "))

while (guess).isalpha():
    print("Invalid input!")
    guess = input("Enter your guess between 1 and 100: ")

while int(guess) < 1 or int(guess) > 100:
    guess = (input("Please,enter your guess between 1 and 100: "))


guess = int(guess)
number_of_guesses = 0
while True:
    if guess > number:
        print("Too big!")
        guess = int(input("Please enter a smaller number: "))
        number_of_guesses+=1
    elif guess < number:
        print("Too small!")
        guess = int(input("Please enter a bigger number: "))
        number_of_guesses+=1
    else:
        print("--------------------")
        print(f"Congrats!! You found a number {number} in {number_of_guesses} guesses!")
        break
