import random

print("Rock Paper Scissors Game - 4 Rounds")

for i in range(4):
    print("\nRound", i + 1)
    
    player = input("Enter rock, paper or scissors: ")
    computer = random.choice(["rock", "paper", "scissors"])
    
    print("Computer chose:", computer)

    if player == computer:
        print("Match Tie")
    elif player == "rock" and computer == "scissors":
        print("You Win")
    elif player == "paper" and computer == "rock":
        print("You Win")
    elif player == "scissors" and computer == "paper":
        print("You Win")
    else:
        print("Computer Wins")
