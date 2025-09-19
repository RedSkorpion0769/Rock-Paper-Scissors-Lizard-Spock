import random
print("================================")
print("Rock Paper Scissors Lizard Spock")
print("================================")
print("")
print("1) ✊")
print("2) ✋")
print("3) ✌️")
print("4) 🦎")
print("5) 🖖")
userInput = int(input("Pick a number: "))
CPU = random.randint(1,5)
print("")
if userInput == 1:
    print("You chose: ✊")
elif userInput == 2:
    print("You chose: ✋")
elif userInput == 3:
    print("You chose: ✌️")
elif userInput == 4:
    print("You chose: 🦎")
elif userInput == 5:
    print("You chose: 🖖")
else:
    print("Wrong input")

if CPU == 1:
    print("CPU chose: ✊")
elif CPU == 2:
    print("CPU chose: ✋")
elif CPU == 3:
    print("CPU chose: ✌️")
elif CPU == 4:
    print("CPU chose: 🦎")
elif CPU == 5:
    print("CPU chose: 🖖")
else:
    print("Error")

if userInput == CPU:
    print("It's a tie!")
elif userInput == 1 and CPU == 2:
    print("The CPU won!")
elif userInput == 1 and CPU == 3:
    print("The player won!")
elif userInput == 1 and CPU == 4:
    print("The player won!")
elif userInput == 1 and CPU == 5:
    print("The CPU won!")
elif userInput == 2 and CPU == 1:
    print("The player won!")
elif userInput == 2 and CPU == 3:
    print("The CPU won!")
elif userInput == 2 and CPU == 4:
    print("The CPU won!")
elif userInput == 2 and CPU == 5:
    print("The player won!")
elif userInput == 3 and CPU == 1:
    print("The CPU won!")
elif userInput == 3 and CPU == 2:
    print("The player won!")
elif userInput == 3 and CPU == 4:
    print("the player won!")
elif userInput == 3 and CPU == 5:
    print("The CPU won!")
elif userInput == 4 and CPU == 1:
    print("The CPU won!")
elif userInput == 4 and CPU == 2:
    print("The player won!")
elif userInput == 4 and CPU == 3:
    print("The CPU won!")
elif userInput == 4 and CPU == 5:
    print("The player won!")
elif userInput == 5 and CPU == 1:
    print("The player won!")
elif userInput == 5 and CPU == 2:
    print("The CPU won!")
elif userInput == 5 and CPU == 3:
    print("The player won!")
elif userInput == 5 and CPU == 4:
    print("The CPU won!")
else:
    print("Error")