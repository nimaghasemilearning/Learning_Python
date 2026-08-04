#guess number
import random

HARD_LEVEL = 5
EASY_LEVEL = 10
turns = 0

#aski art for better experience.
def logo():
    print(""" _______  __   __  _______  _______  _______    __    _  __   __  __   __  _______  _______  ______   
|       ||  | |  ||       ||       ||       |  |  |  | ||  | |  ||  |_|  ||  _    ||       ||    _ |  
|    ___||  | |  ||    ___||  _____||  _____|  |   |_| ||  | |  ||       || |_|   ||    ___||   | ||  
|   | __ |  |_|  ||   |___ | |_____ | |_____   |       ||  |_|  ||       ||       ||   |___ |   |_||_ 
|   ||  ||       ||    ___||_____  ||_____  |  |  _    ||       ||       ||  _   | |    ___||    __  |
|   |_| ||       ||   |___  _____| | _____| |  | | |   ||       || ||_|| || |_|   ||   |___ |   |  | |
|_______||_______||_______||_______||_______|  |_|  |__||_______||_|   |_||_______||_______||___|  |_|""")
    
#function to choose difficulty.
def choose_difficulty():
    #this loop gets the correct value and ignores other answers.
    while True:
        get_difficulty = input("Choose difficulty, Type easy or hard: ").lower()
        print(get_difficulty)
        if get_difficulty not in ("easy", "hard"):
            print("Invalid Input Error...")
        elif get_difficulty == "easy":
            return EASY_LEVEL
        elif get_difficulty == "hard":
            return HARD_LEVEL
        
#function to check user answer and process.
def checking_answer(user_guess, answer, turns):
    if user_guess < answer:
        print("Too Low!")
        return turns - 1
    elif user_guess > answer:
        print("Too High!")
        return turns - 1
    else:
        print(f"Congratulation! The answer was {answer}.")

#this function ask user to play again or not
def play_again():
    while True:
        ask_for_playing = input("Do you want to try again? Type Yes or No:").lower()
        if ask_for_playing == "yes":
            return main()
        elif ask_for_playing == "no":
            return
        else:
            print("Invalid Input.")

#main function is here
def main():
    logo()
    print("I'm thinking of a number between 1 to 100. Guess that!")

    #using random module to create a number between 1 to 100.
    answer = random.randint(1, 100)
    guess = 0
    turns = choose_difficulty()

    while guess != answer:
        print("**********************************************")
        print(f"You have {turns} chances to guess the number.")

        while True:
            try:
                guess = int(input("What's your Guess: "))
                if guess <= 100 and guess >= 1:
                    break
                else:
                    print("Out Of Range!")
            except ValueError:
                print("You should enter numbers!")

        turns = checking_answer(guess, answer, turns)

        if turns == 0:
            print("********************************")
            print(f"  Game Over! The number was {answer}")
            print("********************************")
            break
        else:
            print("Guess again.")

    #ask for playing again
    play_again()
    

main()