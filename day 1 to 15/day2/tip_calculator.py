#bill calculator

print("""  ___ ___ _    _       ___   _   _    ___ _   _ _      _ _____ ___  ___ 
 | _ )_ _| |  | |     / __| /_\ | |  / __| | | | |    /_\_   _/ _ \| _ \\
 | _ \| || |__| |__  | (__ / _ \| |_| (__| |_| | |__ / _ \| || (_) |   /
 |___/___|____|____|  \___/_/ \_\____\___|\___/|____/_/ \_\_| \___/|_|_\\
                                                                        """)

#give the values for calculation
bill = float(input("How much is your total bill? $"))
tip = int(input("How much tip you want to pay? 10, 12 or 15? "))
number_of_people = int(input("How many people will pay? "))

#calculating
tip_percent = tip / 100
totall_tip = bill * tip_percent
totall_bill = bill + totall_tip
splite = totall_bill / number_of_people
result = round(splite, 2)

print(f"Each person should pay ${result}")