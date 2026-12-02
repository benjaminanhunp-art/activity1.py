import random

choices = ["rock", "paper", "scissor"]
choice = random.choice(choices)

user = input("Enter your choice: ")

if user == choice:
    print("its a tie")

elif user == "rock" and choice == "scissor":
    print("You won")

elif user == "paper" and choice == "rock":
    print("You have won")

elif user == "scissor" and choice == "paper":
    print("you have won")

else: 
    print("You lost", choice)