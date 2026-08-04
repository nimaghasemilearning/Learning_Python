"""password generator that gives true value and ignore's wrong input"""

import random

#when is_on is true, this app works till you choose (n) in the end.
is_on = True
while is_on:

    #showing aski art
    print("""    ____ ___  ___  ___  _  _ ____ ____ ___    ____ ____ __   ____ ____ ___  ____ ____ ____ 
    | . \|  \ | _\ | _\ ||| \|   || . \|  \   |  _\| __\| \|\| __\| . \|  \ |_ _\|   || . \\
    | __/| . \[__ \[__ \||\ /| . ||  <_| . \  | [ \|  ]_|  \||  ]_|  <_| . \  || | . ||  <_
    |/   |/\_/|___/|___/|/\/ |___/|/\_/|___/  |___/|___/|/\_/|___/|/\_/|/\_/  |/ |___/|/\_/""")

    #put all characters, numbers and symbols in particular lists.
    CHAR = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'y', 'z']
    NUM = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    SYMBOLS = ['!', '@', '#', '$', '&', '(', ')', '*', '+', '-']

    password = []
    final_password = ""

    #these loops checks true inputs. they are going to ignore wrong answers.
    while True:
        try:
            number_of_chars = int(input("How many charactors you need in your password? "))
            break
        except ValueError:
            print("You should enter number.")
            print("************************")

    while True:
        try:
            number_of_nums = int(input("How many numbers you need in your password? "))
            break
        except ValueError:
            print("You should enter number.")
            print("************************")

    while True:
        try:
            number_of_symbols = int(input("How many symbols you need in your password? "))
            break
        except ValueError:
            print("You should enter number.")
            print("************************")

    #picking characters, numbers and symbols as user choosed.
    for num in range(number_of_chars):
        password.append(random.choice(CHAR))
    for num in range(number_of_nums):
        password.append(random.choice(NUM))
    for num in range(number_of_symbols):
        password.append(random.choice(SYMBOLS))

    random.shuffle(password)
    for num in password:
        final_password += num

    #showing user the final password.
    print(f"Your password is: {final_password}")
    
    #asking user want's to continue or not.
    #this loop ignore's wrong answer.
    while True:
        try:
            still_on = input("\n\nDo you want to try again? type(y/n): ").lower()
            if still_on in ("y", "n"):
                break
        except ValueError:
            print("Wrong answer...")
            print("***************")

    #checking should program ends here or not.
    if still_on == "y":
        is_on = True
    else:
        is_on = False