f = open("in.txt", "r")
for line in f:
    print(line)
f = open("in.txt", "r")
for line in f:
    print(line,end="")
print("")
f = open("in.txt", "r")
for line in f:
    line = line.rstrip()
    print(line)
print("")
try:
    f = open("peter.txt", "r")
    for line in f:
        print(line,end="")
except FileNotFoundError:
    print("Could not find the file peter.txt.")
print("")
import numpy as np
try:
    data = np.genfromtxt("films.csv", delimiter=",", dtype=str, skip_header=1)
except FileNotFoundError:
    print("Could not find the file films.csv.")
titles = data[:,0]
dates = data[:,1]
for i in range(len(titles)):
    print(f"{titles[i]} was released in {dates[i]}.")
print("")
f = open("out.txt","w")
f.write("Hello, World!")
f.write("\nA second line")
f.close()
f = open("out.txt","a")
f.write("\nAn extra line added later")
f.close()
from random import randint
stuff_to_ouput = []
for i in range(0,10):
    a = []
    for j in range(0,8):
        a.append(randint(0,100))
    stuff_to_ouput.append(a)
f = open("out.csv","w")
for line in stuff_to_ouput:
    for item in line:
        f.write("{},".format(item))
    f.write("\n")
f.close()
