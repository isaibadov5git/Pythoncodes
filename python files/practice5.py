import random

#print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")

# ● ┌ ─ ┐ │ └ ┘

dict_dice = {
    1: ("┌───────┐",
        "│       │",
        "│   ●   │",
        "│       │",
        "└───────┘"),
    2: ("┌───────┐",
        "│ ●     │",
        "│       │",
        "│     ● │",
        "└───────┘"),
    3: ("┌───────┐",
        "│ ●     │",
        "│   ●   │",
        "│     ● │",
        "└───────┘"),
    4: ("┌───────┐",
        "│ ●   ● │",
        "│       │",
        "│ ●   ● │",
        "└───────┘"),
    5: ("┌───────┐",
        "│ ●   ● │",
        "│   ●   │",
        "│ ●   ● │",
        "└───────┘"),
    6: ("┌───────┐",
        "│ ●   ● │",
        "│ ●   ● │",
        "│ ●   ● │",
        "└───────┘")
}
choices = (1,2,3,4,5,6)
list_of_dices = []

number_of_dice = int(input("How many dices? "))
for i in range(1,number_of_dice+1):
    dices = random.choice(choices) 
    list_of_dices.append(dices)


counter = 0
for i in list_of_dices:
    counter+=i
    

for i in range(5):
    for j in list_of_dices:
        print(dict_dice[j][i],end="")    
    print()

print(f"Sum of dices: {counter}")    
    