import random
print("Rock,Paper,Scissors")
print("Select rock pare or scissorss")
print("Type exit to close the game")
playerscore=0
computerscore=0
while True:
    choice=input("Select your option")
    computerchoice=random.choice(["rock","paper","scissors"])
    if choice=="exit":
        print("Clossing the program")
        break
    if choice==computerchoice:
        print("It's a draw both you and the computer selected the same choice")
    if choice=="paper" and computerchoice=="scissors":
        print("Computer chose scissors hence computer wins")
        computerscore+=1
    if choice=="rock" and computerchoice=="paper":
        print("Computer chose paper hence computer wins")
        computerscore+=1
    if choice=="scissors" and computerchoice=="rock":
        print("Computer chose rock hence computer wins")
        computerscore+=1
    if choice=="scissors" and computerchoice=="paper":
        print("You chose scissors hence you win")
        playerscore+=1
    if choice=="paper" and computerchoice=="rock":
        print("You chose paper hence you win")
        playerscore+=1
    if choice=="rock" and computerchoice=="scissors":
        print("You chose rock hence you win")
        playerscore+=1