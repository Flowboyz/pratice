from art import text2art
#lottery game
result = text2art("LOTTERY GAME")
print(result)

#game guideline
value = (
         """
         if the total of the three numbers is the same as the lucky number, you win $100
         Rules to play
         1. select 1st number (within 1 to 5)
         2. select 2nd number (within 1 to 5)
         3. select 3rd number (within 1 to 5)
         4. click enter and wait
         """)
print(value.upper())

#importing python libraries
import random
import math
import sys


#input your numbers
print ("")
playerChoice1 = input(("select first number ranging from 1 to 5 >>"))
playerChoice2 = input(("select second number ranging from 1 to 5 >>"))
playerChoice3 = input(("select third number ranging from 1 to 5 >>"))

#to detect if input is empty
if not playerChoice1 or not playerChoice2 or not playerChoice3:
    sys.exit("try input something nah")

#to detect errors
if playerChoice1 < '1' or playerChoice1 > '5' :
    sys.exit("input a number within range 1 to 5")
if playerChoice2 < '1' or playerChoice2 > '5' :
    sys.exit("input a number within range 1 to 5")
if playerChoice3 < '1' or playerChoice3 > '5' :
    sys.exit("input a number within range 1 to 5")
    
#to add players choices
playerInput = int(playerChoice1) + int(playerChoice2) + int(playerChoice3)


#for computer to pick a choice
luckyNumber = random.randrange(3,16)
luckyNo = int(luckyNumber)

#players and computer results
print("")
print("you number is " + str(playerInput) )
print("lucky number is " + str(luckyNo) )


#to merge result and decide the winner
if playerInput == luckyNo:
    print ("you won $100")
else:
    print("you lost,try again")




