import random

name = input("Enter your name: ")
print("Hello ",name)

def get_choices():
    choices = ["rock","paper","scissors"]
    player_choice = input("Enter your choice(rock, paper, scissors).\n").lower()

    while player_choice not in choices:
        print("\nInvalid Input, try Again\n")
        player_choice = input("Enter your choice(rock, paper, scissors)\n\n").lower()
    
    print (name,"'s choice : ",player_choice)

    computer_choice = random.choice(choices)

    print("\nComputer's choice : ",computer_choice)

    return player_choice,computer_choice

rules = {
    "rock" : "scissors",
    "paper": "rock",
    "scissors": "paper"
}

player,computer = get_choices()

if player==computer:
    print("It is a tie")
elif rules[player] == computer:
    print("Player Wins...")
else :
    print("Computer wins...")
    
    



