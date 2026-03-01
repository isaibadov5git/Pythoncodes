
menu = {"1: Pizza" : 15.90,"2: Macaron" : 12.50, "3: Pasta" : 7.52, "4: Kabab" : 16.76}
def menu_pict(m):
    

    print("--------MENU--------")
    for name , price in m.items():
        print(f"{name}-----{price}")

    print("--------------------")

menu_pict(menu)
choice = None
choices = []
names = list(menu.keys())

while True:
    choice = input("Enter your choice('q' to quit): ")
    menu_pict(menu)
    if choice.lower() == 'q':
        print("Quiting the Menu.....")
        break
    #choice = int(choice)
    elif choice.isalpha():
        print("Invalid input!")
        choice = input("Enter your choice('q' to quit): ")
    elif int(choice) >= 1 and int(choice) <= 4 :
        choice = int(choice)
        number = 0
        while number == False:
            
            number = int(input(f"How much would you want ({names[choice-1]}) ?"))
            for j in range(number):
                choices.append(choice)
    

prices = list(menu.values())

sum_of_prices = 0
for i in choices:
    sum_of_prices+=prices[i-1]

print(f"Your total bill: {sum_of_prices}")