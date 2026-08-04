#simple calculator with functions

#aski art
def logo():
    print("""   ___      _            _       _             
  / __\__ _| | ___ _   _| | __ _| |_ ___  _ __ 
 / /  / _` | |/ __| | | | |/ _` | __/ _ \| '__|
/ /__| (_| | | (__| |_| | | (_| | || (_) | |   
\____/\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                               """)
    
#function of + operation
def add(num1, num2):
    return num1 + num2

#function of - operation
def subtract(num1, num2):
    return num1 - num2

#function of * operation
def multipy(num1, num2):
    return num1 * num2

#function of / operation
def devide(num1, num2):
    return num1 / num2

#this dictionary has operation symbols and their value calculates the number with top functions
operations = {
    "+": add,
    "-": subtract,
    "*": multipy,
    "/": devide
}

#Main function
def calculator():

    is_on = True
    calculating = True

    #program runs here till is_on changes to False
    while is_on:

        logo()
        
        #this loop gets the true value and ignores other inputs
        while True:
            try:
                first_number = float(input("Enter first number: "))
                break
            except ValueError:
                print("Value Error, please enter number!")

        #showing operation to user
        while calculating:
            for symbol in operations:
                print(symbol)

            #this loop gets true operation and ignores other inputs
            while True:
                    operation_symbol = input("Pick an operation: ")
                    if operation_symbol in operations:
                        break
                    else:
                        print("Error... Enter the symbols of operation.")

            #this loop does the same work with getting true value
            while True:
                try:
                    second_number = float(input("Enter the next number: "))
                    break
                except ValueError:
                    print("Value Error. please enter number!")

            #calculating
            result = operations[operation_symbol](first_number, second_number)
            #showing result to user
            print(f"Result: {result}")

            #asking user wants to continue with result or not. program wont be killed.
            while True:
                end_current_calculating = input(f"Do you want to continue with {result}? type y for yes, and n for no: ").lower()
                if end_current_calculating not in ("y", "n"):
                    print("Choose the correct letter.")
                elif end_current_calculating == "y":
                    first_number = result
                    calculating = True
                    break
                elif end_current_calculating == "n":
                    calculating = False
                    break 

        #asking user wants to quit program or not. ignores fake inputs.
        while True:
            turn_off = input("Do you want continue with the Calculator? type(y|n): ").lower()
            if turn_off not in ("y", "n"):
                print("Just type -> y <- for yes and -> n <- for no... ")
            elif turn_off == "n":
                is_on = False
                break
            elif turn_off == "y":
                calculating = True
                is_on = True
                break

calculator()