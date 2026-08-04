#adventure game
print("Welcome to Treasure Island. Your mission is to find the Treasure.")
choice1 = input("You are at a crossroad, Where do you want to go? Type 'left' or 'right'... ").lower()

if choice1 == "left":
    choice2 = input("You've come to a lake, there is an island in the middle of the lake. Type 'wait' to wait for a boat or type 'swim' to swim across.").lower()
    if choice2 == "wait":
        print("On the way...")
        choice3 = input("You arrive at the island unharmed." \
        "There is house with 3 doors. One red, one yellow" \
        "and one blue." \
        "Which color do you choose?").lower()
        
        if choice3 == "red":
            print("It's a room full of fire. Game Over.")
        if choice3 == "yellow":
            print("You found the treasure. You Win!")
        if choice3 == "blue":
            print("You got stuck with snakes, Game Over.")

    elif choice2 == "swim":
        print("You died by sharks, Game Over.")
    else:
        print("Invalid input! Game Over.")

elif choice1 == "right":
    print("You fell in to a hole. Game over.")
else:
    print("Invalid input! Game Over.")