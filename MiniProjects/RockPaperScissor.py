"""
Workflow:
1. input from user(rock, paper, scissor)
2. computer choice(rock, paper, scissor)
3. Result print
cases:
A -  rock
rock - rock = tie
rock - paper = paper win
rock- scissor = rock win

B- paper
paper -paper = tie
paper - rock = paper win
paper - scissor = scissor win

C- scissor
scissor- scissor = tie
scissor- papaer = scissor win
scissor -rock = rock win
"""
import random

item_list = ["Rock", "Paper", "Scissor"]
user_choice = input("Enter you move(Rock, Paper, Scissor)::")
comp_choice = random.choice(item_list)

print(f"User choice= {user_choice}, Computer choice= {comp_choice}")

if user_choice == comp_choice:
    print("Both chooses same and match tie..!")
elif user_choice.lower() == "rock":
    if comp_choice.lower() == "paper":
        print(f"Computer wins!!")
    else:
        print("User wins!!")
elif user_choice.lower() == "paper":
    if comp_choice.lower() == "rock":
        print("User wins!!")
    else:
        print("Computer wins!!")
elif user_choice.lower() == "scissor":
    if comp_choice.lower() == "paper":
        print("Computer wins!!")
    else:
        print("User wins!!")