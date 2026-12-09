from random import *
x = randint(1,100)
a = int(input("Pick a number between 1 and 100: "))
def lives(count):
    if count == 0:
        print("You lose! The correct number was: ", x)
    else:
        print("Current Lives:")
        print(count)
count = 5
while a != x and count > 0:
    if a>x:
        print("The correct number is smaller")
        a = int(input("Pick again: "))
        lives(count-1)
        count = count-1
    elif a<x:
        print("The correct number is larger")
        a = int(input("Pick again: "))
        lives(count-1)
        count = count-1
    else:
        print("You are correct!")
        break

        
