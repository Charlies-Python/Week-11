from sympy import *
from sympy.abc import x
f = sin((x**2)+3) - exp(x) + 5*x**3 - 6*x**2 + 4
d = diff(f,x)
need_input = True
while need_input == True:
    try:
        t = float(input("Pick a number to be x0: "))
        if t > 1000000000000000:
            print(float(input("Now pick a number to be x0: ")))
        else:
            need_input == False
            break
    except IndexError:
        print("No text entered.")
y = t-((f.subs(x,t))/(d.subs(x,t)))
yn = y
while True :
    ye = yn-((f.subs(x,yn))/(d.subs(x,yn)))
    yn = ye
    if yn-((f.subs(x,yn))/(d.subs(x,yn))) == yn:
        break
print(f"{yn} is a root of the function")
