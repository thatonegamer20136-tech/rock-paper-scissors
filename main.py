import random

choices=["paper","rock","scissors"]

def determine_winner(user_choice,computer_choice):
    if user_choice==computer_choice:
         return "its a tie!"
    elif (user_choice=="rock"and computer_choice=="scissors")or\
        (user_choice=="paper"and computer_choice=="rock")or\
        (user_choice=="scissors"and computer_choice=="paper"):
      return "you win"
    else:
        return "you lost bozo"
while True:

    user_choice=input("choose your next move hero (quit to stop): ")

    if user_choice=="quit":
        print("why quit too soon") 
        break
    elif user_choice not in choices:
        print("choice invalide try again lil bro")
        continue

    computer_choice=random.choice(choices)
    print(f"computer chose:{computer_choice}")
    print(f"you chose:{user_choice}")
    print(determine_winner(user_choice,computer_choice))
    print("_"*20)