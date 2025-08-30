# Author = Jahhan Pansari
# Copyright Infrigments.

import random

def gamewin(computer, you):
    if computer == you:
        return None
    elif computer == 's':
        if you == 'w':
            return False
        elif you == 'g':
            return True
    elif computer == 'w':
        if you == 's':
            return True
        elif you == 'g':
            return False
    elif computer == 'g':
        if you == 'w':
            return True
        elif you == 's':
            return False    
        
def timpass():
    pass
print("Computer's Turn: Snake(s), Water(W), or Gun(G)? ")
randomnumber = random.randint(1, 3)
if randomnumber == 1:
    computer = 's'
elif randomnumber == 2:
    computer = 'w'
elif randomnumber == 3:
    computer = 'g'

you = input("Player's Turn: Snake(s), Water(W), or Gun(G)?\n ")

a = gamewin(computer, you)

print(f"Computer chose {computer}")
print(f"You chose {you}")


if a == None:
    print("The Game Is A Tie!")
elif a:
    print("You win!")
else:
    print("You Lose):")





