def printme(i):
    print("You asked me to print out this: {}".format(i))
printme(7)
printme("Hello, world!")
printme(5*9)
printme(1/7)

def doubleme(number):
    return 2*number

a = doubleme(2)
b = doubleme(57)
c = doubleme(-5)

print((a,b,c))

def is_square(n):
    if n<1:
        return False
    else:
        for i in range(int(n/2)+1):
            if i*i == n:
                return True
        return False
for i in range(0,100):
    if is_square(i):
        print(i)
print("And now for something completely different...")

outputstr = ""
def what_outcome(input):
    if input == 11:
        outputstr = "Houston, Tranquillity Base here. The Eagle has landed."
    elif input == 13:
        outputstr = "Okay, Houston, we've had a problem here."
    print(outputstr)
    
what_outcome(11)
print(outputstr)
