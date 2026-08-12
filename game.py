import random
import sys
print("Let's play a game of rock_paper_scissor")

#==================
#computer input
#==================

choices=["rock","paper","scissor"]
computer = random.choice(choices)

#==================
#user input
#==================


user=input("\n chose one of the throws :- rock,paper,scissor \n ")
if(user=="rock"):
     print("user chose :- \n",user)
elif(user=="paper"):
     print("user chose :- \n",user)
elif(user=="scissor"):
     print("user chose :- \n",user)
else:
    print("Invalid choice")
    sys.exit()


print("computer chose :- \n",computer)

#==================
#logic behind the game
#==================

if(user=="rock" and computer=="scissor" or user=="scissor" and computer=="paper" or user=="paper" and computer=="rock" ):
    print("User Wins")
elif(user==computer):
    print("Draw")
elif(user=="rock" and computer=="paper" or user=="scissor" and computer=="rock" or user=="paper" and computer=="scissor"):
    print("Computer wins")
else:
    print("Invalid choice")
