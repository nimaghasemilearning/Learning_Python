#loop, range
#password generator
import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))

password = []

for times in range(nr_letters):
    password.append(random.choice(letters))
for times in range(nr_numbers):
    password.append(random.choice(numbers))
for times in range(nr_symbols):
    password.append(random.choice(symbols))

random.shuffle(password)

final_password = ""
for times in password:
    final_password += times

print(f"Your password is {final_password}")