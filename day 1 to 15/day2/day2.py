print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15?" ))
people_numbers = int(input("How many people to splite the bill? "))

tip_as_percent = tip / 100
total_tip_amount = bill * tip_as_percent
total_bill = total_tip_amount + bill
bill_per_person = total_bill / people_numbers
result = round(bill_per_person, 2)

print(f"\nEach person should pay: ${result}")