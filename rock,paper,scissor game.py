# rock , paper , scissors game

import random

options = ("rock", "paper", "scissors")

while True:
    player = None
    computer = random.choice(options)
    running = True


    while player not in options:
            player = input("Enter a choice (Rock , paper , scissors):")

    print(f"player:{player}")
    print(f"computer:{computer}")

    if player == computer:
            print("it's a tie!")
    elif player == "rock" and computer == "scissors":
            print("You win!")
    elif player == "paper" and computer == "rock":
            print("You win!")
    elif player == "scissors" and computer == "rock":
            print("You win!")
    else:
            print("You lose!")

    if not input("play again? (y/n):").lower() == "y":
           print("thanks for playing.")