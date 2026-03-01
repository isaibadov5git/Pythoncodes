def func2():
    height = int(input("Enter a height: "))
    for i in range(1, height + 1):
        
        for j in range(height - i):
            print(" ", end="")
        
        for k in range(2 * i - 1): 
            if i==1 or i==height:
                print("$",end="") 
            elif (k == 0 or k == 2*i-2):
                print("$", end="")
            else:
                print(" ", end="")
        
        print()

func2()
