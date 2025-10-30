import random

user_choice = int(input("enter the number: 0 for rock, 1 for paper, 2 for scissors"))

computer = [0, 1, 2]
computer_choice = random.choice(computer)
if computer_choice == 0:
    print("computer: 'ROCK'")
elif computer_choice == 1:
    print("computer: 'paper'")
else:
    print("computer: 'scissor'")

if user_choice == 0:
    print("user_choice: 'ROCK'")
elif user_choice == 1:
    print("user_choice: 'paper'")
else:
    print("user_choice: 'scissor'")

if 0 <= user_choice < 3:
    if computer_choice > user_choice:
        print("you lose")
    elif computer_choice < user_choice:
        print("you win")
    elif computer_choice == 2 and user_choice == 0:
        print("you win")
    elif computer_choice == 0 and user_choice == 2:
        print("you lose")
    else:
        print("it is a draw")

else:
    print("invalid entry")











