"""this game created without function and it get's true inputs and ignore's invalid input from user."""
import random

#import getpass for not showing player chossing.
import getpass

#aski art for better experience.
rock = """
    -------
---'    ___)
       (____)
       (____)
       (___)
---,__(___)    
"""

paper = """
    -------
---'   ____)____
         _______)
        _________)
       _________)
---,_________)
"""

scissors = """
    -------
---'    ___)____
          ______)
        _________)
      (____)
---,__(___)
"""
#creating a list with all game actions.
actions = ["rock", "paper", "scissors"]

#game will run when game_on is True.
game_on = True
while game_on:
    print("""  ___         _     ___                      ___     _                   
 | _ \___  __| |__ | _ \__ _ _ __  ___ _ _  / __| __(_)______ ___ _ _ ___
 |   / _ \/ _| / / |  _/ _` | '_ \/ -_) '_| \__ \/ _| (_-<_-</ _ \ '_(_-<
 |_|_\___/\__|_\_\ |_| \__,_| .__/\___|_|   |___/\__|_/__/__/\___/_| /__/
                            |_|                                          """)

    #asking user wants to play solo or due.
    chossing_game_mode = input("Do you want to play with Computer or Player vs Player? type(Com, PvP): ").lower()
    if chossing_game_mode == "com":
        rounds = 1
        player_won_rounds = 0
        computer_won_rounds = 0

        #when user selected computer mode, com_mode runs till computer or user wins.
        com_mode = True
        while com_mode:
            computer_choice = random.choice(actions)
            while True:
                try:
                    player_input = int(input("Enter 1 for rock, 2 for paper, 3 for scissors: "))
                    if player_input in (1, 2, 3):
                        break
                    else:
                        print("Invalid input! Please enter 1, 2 or 3.")
                except ValueError:
                    print("Invalid input! Please enter a number.")
            player_choice = actions[player_input - 1]

            #checking all game actions.
            if player_choice == "rock" and computer_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(rock)
                print("Computer choice:")
                print(rock)
                print("DRAW!")
                rounds += 1

            elif player_choice == "paper" and computer_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(paper)
                print("Computer choice:")
                print(paper)
                print("DRAW!")
                rounds += 1

            elif player_choice == "scissors" and computer_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(scissors)
                print("Computer choice:")
                print(scissors)
                print("DRAW!")
                rounds += 1

            elif player_choice == "rock" and computer_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(rock)
                print("Computer choice:")
                print(scissors)
                print("You Won this Round!")
                player_won_rounds += 1
                if player_won_rounds == 5:
                    print(f"Congratulation! You won the Computer in {rounds} Round.")
                    com_mode = False
                else:
                    rounds += 1

            elif player_choice == "paper" and computer_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(paper)
                print("Computer choice:")
                print(rock)
                print("You Won this Round!")
                player_won_rounds += 1
                if player_won_rounds == 5:
                    print(f"Congratulation! You won the Computer in {rounds} Round.")
                    com_mode = False
                else:
                    rounds += 1

            elif player_choice == "scissors" and computer_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(scissors)
                print("Computer choice:")
                print(paper)
                print("You Won this Round!")
                player_won_rounds += 1
                if player_won_rounds == 5:
                    print(f"Congratulation! You won the Computer in {rounds} Round.")
                    com_mode = False
                else:
                    rounds += 1

            elif player_choice == "rock" and computer_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(rock)
                print("Computer choice:")
                print(paper)
                print("You Lost this Round!")
                computer_won_rounds += 1
                if computer_won_rounds == 5:
                    print(f"Computer won in {rounds} Round. Try next time ;)")
                    com_mode = False
                else:
                    rounds += 1

            elif player_choice == "paper" and computer_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(paper)
                print("Computer choice:")
                print(scissors)
                print("You Lost this Round!")
                computer_won_rounds += 1
                if computer_won_rounds == 5:
                    print(f"Computer won in {rounds} Round. Try next time ;)")
                    com_mode = False
                else:
                    rounds += 1

            elif player_choice == "scissors" and computer_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Your choice:")
                print(scissors)
                print("Computer choice:")
                print(rock)
                print("You Lost this Round!")
                computer_won_rounds += 1
                if computer_won_rounds == 5:
                    print(f"Computer won in {rounds} Round. Try next time ;)")
                    com_mode = False
                else:
                    rounds += 1
                #statement of com mode ends here.
    
    #when user select's player vs player, this mode will run till one of them wins.
    if chossing_game_mode == "pvp":
        rounds = 1
        player1_won_rounds = 0
        player2_won_rounds = 0

        pvp_mode = True
        while pvp_mode:
            #each player choose their action.
            while True:
                try:
                    player1_input = int(getpass.getpass("Player1 turn, Enter 1 for rock, 2 for paper, 3 for scissors(type then press enter): "))
                    if player1_input in (1, 2, 3):
                        break
                    else:
                        print("Error...!")
                except ValueError:
                    print("Invalid Input...! Player1 Please Enter (1, 2, 3)")

            while True:
                try:
                    player2_input = int(getpass.getpass("Player2 turn, Enter 1 for rock, 2 for paper, 3 for scissors(type then press enter): "))
                    if player2_input in (1, 2, 3):
                        break
                    else:
                        print("Error...!")
                except ValueError:
                    print("Invalid Input...! Player2 Please Enter (1, 2, 3)")
                    
            player1_choice = actions[player1_input - 1]
            player2_choice = actions[player2_input - 1]

            #checking players action and calculate did someone win or not.
            if player1_choice == "rock" and player2_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(rock)
                print("Player2 choice:")
                print(rock)
                print("DRAW!")
                rounds += 1

            elif player1_choice == "paper" and player2_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(paper)
                print("Player2 choice:")
                print(paper)
                print("DRAW!")
                rounds += 1

            elif player1_choice == "scissors" and player2_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(scissors)
                print("Player2 choice:")
                print(scissors)
                print("DRAW!")
                rounds += 1

            elif player1_choice == "rock" and player2_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(rock)
                print("Player2 choice:")
                print(scissors)
                print("Player1 Won this Round.")
                player1_won_rounds += 1
                if player1_won_rounds == 5:
                    print(f"Congratulation, Player1 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1

            elif player1_choice == "paper" and player2_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(paper)
                print("Player2 choice:")
                print(rock)
                print("Player1 Won this Round.")
                player1_won_rounds += 1
                if player1_won_rounds == 5:
                    print(f"Congratulation, Player1 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1

            elif player1_choice == "scissors" and player2_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(scissors)
                print("Player2 choice:")
                print(paper)
                print("Player1 Won this Round.")
                player1_won_rounds += 1
                if player1_won_rounds == 5:
                    print(f"Congratulation, Player1 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1

            elif player1_choice == "scissors" and player2_choice == "rock":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(scissors)
                print("Player2 choice:")
                print(rock)
                print("Player2 Won this Round.")
                player2_won_rounds += 1
                if player2_won_rounds == 5:
                    print(f"Congratulation, Player2 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1

            elif player1_choice == "rock" and player2_choice == "paper":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(rock)
                print("Player2 choice:")
                print(paper)
                print("Player2 Won this Round.")
                player2_won_rounds += 1
                if player2_won_rounds == 5:
                    print(f"Congratulation, Player2 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1

            elif player1_choice == "paper" and player2_choice == "scissors":
                print("--------------------------")
                print(f"Round {rounds}")
                print("Player1 choice:")
                print(paper)
                print("Player2 choice:")
                print(scissors)
                print("Player2 Won this Round.")
                player2_won_rounds += 1
                if player2_won_rounds == 5:
                    print(f"Congratulation, Player2 Won in {rounds} Rounds!")
                    pvp_mode = False
                else:
                    rounds += 1
            #statement of player vs player mode ends here.

            else:
                print("Invalid input.")
    
    #ask user want's to restart the game of not
    end_question = True
    while end_question:
        continue_or_not = input("Do you want to play again or not? (y|n)").lower()
        if continue_or_not == "y":
            game_on = True
            end_question = False
            print("\n" * 20)
        elif continue_or_not == "n":
            game_on = False
            end_question = False
        else:
            print("Invalid input...")