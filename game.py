import random
choices = ["rock","paper","scissors"]
computer = random.choice(choices)
player = input("choice rock,paper or scissors:").lower()

if player== computer:
    print("its a tie")
elif (player== "rock" and computer == "scissors")or \
     (player=="paper" and computer =="rock")or \
     (player=="scissors" and computer=="paper"):
    print("you win")
else:
    print("Computer wins!")



 

