print("Exercise 1")
def null(number):
    print("There is no message here...")
null(1)
null(82)
null(1000000000000000)
print("")
print("Exercise 2")
def echo(i):
    print("Here is your string: {}".format(i))
echo(32*3)
echo("Have a great day")
echo(345932575982/439)
print("")
print("Exercise 3")
def seventimes(number):
    return 7*number
a = seventimes(23)
print(a)
b = seventimes(52)
print(b)
c = seventimes(1636)
print(c)
print("")
print("Exercise 4")
def absolute(x):
    if x<0:
        return (-1)*x
    else:
        return x
a = absolute(-12)
print(a)
b = absolute(59)
print (b)
c = absolute(-12.84)
print(c)
print("")
print("Exercise 5")
print(bin(94))
print(bin(203))
print(bin(8729))
print("")
print("Exercise 6")
BillyJoel = ["Harry Truman", "Doris Day", "Red China", "Johnny Ray", "South Pacific", "Walter Winchell", "Joe DiMaggio"]
print(len(BillyJoel))
JusticeLeague = ["Batman", "Superman", "Wonder Woman", "The Flash", "John Stewart", "Martian Manhunter", "Hawkgirl", "Aquaman", "Zatanna", "Dr Fate", "Green Arrow", "Black Canary"]
print(len(JusticeLeague))
print("")
print("Exercise 7")
find = [int("72"), int("821"), int("324"), int("91"), int("284")]
print(max(find))
print("")
print("Exercise 8")
print(max("2", "214", "72", "12"))
print("")
print("Exercise 9")
print(min(find))
print("")
print("Exercise 10")
print(round(2.92382942356, 5))
print(round(792.5555592234, 2))
print(round(12.0000006, 6))
