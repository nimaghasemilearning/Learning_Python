#Hangman Game

stages = ["""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
============
||        ||
""", """
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
============
||        ||
""", """
  +---+
  |   |
  O   |
 /|\  |
      |
      |
============
||        ||
""", """
  +---+
  |   |
  O   |
 /|   |
      |
      |
============
||        ||
""", """
  +---+
  |   |
  O   |
  |   |
      |
      |
============
||        ||
""", """
  +---+
  |   |
  O   |
      |
      |
      |
============
||        ||
""", """
  +---+
  |   |
      |
      |
      |
      |
============
||        ||
"""]

import random

print("Welcome to the HANGMAN!")

lives = 6

word_list = ["aardwark", "baboon", "camel"]

chosenword = random.choice(word_list)

placeholder = ""
word_length = len(chosenword)

for position in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False

correct_letters = []

while not game_over:

    guess = input("Guess a letter: ").lower()

    if guess in correct_letters:
        print(f"You've already guessted {guess}")

    display = ""

    for letter in chosenword:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    
    print(display)

    if guess not in correct_letters:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")

        if lives == 0:
            game_over = True
            print("*********************You Lose*********************")
            print(f"The word was -> {chosenword}")

    if "_" not in display:
        game_over = True
        print("*********************You Won!*********************")
    
    print(stages[lives])