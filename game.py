import random

print("************************")
print("   ROCK PAPER SCISSOR GAME")
print("================================")

choices = ["rock", "paper", "scissor"]


user_score = 0
computer_score = 0
draw_score = 0

while True:

  
    computer = random.choice(choices)

    
    user = input(
        "\nChoose one: rock, paper, or scissor\n"
    ).lower()

    if user not in choices:
        print("❌ Invalid choice! Please choose rock, paper, or scissor.")
        continue

    print("\nYou chose      :", user)
    print("Computer chose :", computer)

  
    if user == computer:
        print("🤝 Draw!")
        draw_score += 1

    elif (
        (user == "rock" and computer == "scissor")
        or (user == "scissor" and computer == "paper")
        or (user == "paper" and computer == "rock")
    ):
        print("🎉 You Win!")
        user_score += 1

    else:
        print("💻 Computer Wins!")
        computer_score += 1

 
    print("\n--------------------------")
    print("         SCORE")
    print("--------------------------")
    print("You      :", user_score)
    print("Computer :", computer_score)
    print("Draws    :", draw_score)
    print("--------------------------")

  
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n==========================")
        print("       FINAL SCORE")
        print("==========================")
        print("You      :", user_score)
        print("Computer :", computer_score)
        print("Draws    :", draw_score)
        print("==========================")
        print("Thanks for playing! 👋")
        break
