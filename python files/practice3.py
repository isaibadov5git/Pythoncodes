def check(n):
    squared_number = n**2
    n = str(n)
    squared_number = str(squared_number)
    list1 = []
    
    #Converting to reversed number

    for i in range(-1,-(len(n)+1),-1):
        list1.append(n[i])

    n_2 = ""
    for j in range(len(n)):
        n_2 = n_2 + list1[j]


    list2 = []
    for k in range(-1,-(len(squared_number)+1),-1):
        list2.append(squared_number[k])

    squared_number_2 = ""
    for m in range(len(squared_number)):
        squared_number_2 = squared_number_2 + list2[m]


    if int(n_2)**2 == int(squared_number_2):
        return True
    else:
        return False
    
    
number = int(input("Enter a number: "))
if check(number):
    print("Reversed of a number also equals to a reversed of squared number.")
    print("---------MATH MAGIC---------")
else:
    print("It is not a math magic")