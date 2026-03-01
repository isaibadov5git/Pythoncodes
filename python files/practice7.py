import string
while True:
    password = input("Enter password to crack(********): ")
    if len(password) == 8:
        break

strings = list(string.ascii_letters + string.digits + string.punctuation)
print(strings)
initial_password = "aaaaaaaa"

print(f"Initial password: {initial_password}")
password2 = ""
initial_password = list(initial_password)
number_of_attempts = 0

while True:
    for i in range(len(initial_password)):
        for j in range(len(strings)):
            initial_password[i] = strings[j]
            
            if initial_password[i] == password[i]:
               
                #print(''.join(initial_password))
                break
            print(''.join(initial_password))
            number_of_attempts+=1
    print(''.join(initial_password))       
    print("Password cracked!")
    print(f"Your password is {''.join(initial_password)}")
    print(f"Number of attempts: {number_of_attempts}")
    break

