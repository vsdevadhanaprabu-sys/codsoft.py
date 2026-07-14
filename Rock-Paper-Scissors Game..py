import random
choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
print("      ROCK - PAPER - SCISSORS GAME")
print("Rules:")
print("Rock beats Scissors")
print("Scissors beat Paper")
print("Paper beats Rock")
print()
while True:
    user_choice = input("Enter Rock, Paper, or Scissors: ").lower()
    if user_choice not in choices:
        print("Invalid choice! Please try again.\n")
        continue
    computer_choice = random.choice(choices)
    print("\nYour Choice     :", user_choice.capitalize())
    print("Computer Choice :", computer_choice.capitalize())
    if user_choice == computer_choice:
        print("Result: It's a Tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("Result: You Win!")
        user_score += 1
    else:
        print("Result: Computer Wins!")
        computer_score += 1
    print("\nSCORE")
    print("You      :", user_score)
    print("Computer :", computer_score)
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        break
print("           FINAL SCORE")
print("You      :", user_score)
print("Computer :", computer_score)
if user_score > computer_score:
    print("Congratulations! You won the game.")
elif computer_score > user_score:
    print("Computer won the game. Better luck next time!")
else:
    print("The game ended in a tie.")
print("\nThank you for playing!")