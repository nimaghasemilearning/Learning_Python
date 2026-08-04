#Random Module, Lists
#rock, paper and scissors
import random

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

actions = ["rock", "scissors", "paper"]
player_choice = int(input("What do you choose? Type 0 for Rock, 1 for scissors or 2 for paper: "))
computer_choice = random.choice(actions)

if actions[player_choice] == computer_choice:
    if actions[player_choice] == "rock":
        print("Your choice:")
        print(rock)
        print("Computer choice:")
        print(rock)
        print("Draw!")
    elif actions[player_choice] == "scissors":
        print("Your choice:")
        print(scissors)
        print("Computer choice:")
        print(scissors)
        print("Draw!")
    elif actions[player_choice] == "paper":
        print("Your choice:")
        print(paper)
        print("Computer choice:")
        print(paper)
        print("Draw!")
elif  actions[player_choice] == "rock" and computer_choice == "paper":
    print("Your choice:")
    print(rock)
    print("Computer choice:")
    print(paper)
    print("You lose :(")
elif actions[player_choice] == "rock" and computer_choice == "scissors":
    print("Your choice:")
    print(rock)
    print("Computer choice:")
    print(scissors)
    print("You win :)")
elif actions[player_choice] == "paper" and computer_choice == "scissors":
    print("Your choice:")
    print(paper)
    print("Computer choice:")
    print(scissors)
    print("You lose :(")
elif actions[player_choice] == "paper" and computer_choice == "rock":
    print("Your choice:")
    print(paper)
    print("Computer choice:")
    print(rock)
    print("You win :)")
elif actions[player_choice] == "scissors" and computer_choice == "rock":
    print("Your choice:")
    print(scissors)
    print("Computer choice:")
    print(rock)
    print("You lose :(")
elif actions[player_choice] == "scissors" and computer_choice == "paper":
    print("Your choice:")
    print(scissors)
    print("Computer choice:")
    print(paper)
    print("You win :)")