from sympy import *
from sympy.abc import x
import numpy as np
B = np.array([[4, -4, -9, -7, 0, 7], [3, -1, 4, 10, 8, -2], [2, -3, 3, 2, -8, 7], [5, -4, -2, 0, 10, -4], [7, 9, 5, 5, 4, -7]])
print(B)
f = B[0,0]*cos(B[1,0]*x + B[2,0]) + B[3,0]*exp(-B[4,0]*x)
pprint(f)
f.subs(x,7)
print(f.subs(x,7))
print(diff(diff(f,x),x))
print(integrate(f,[x,pi,2*(10**0.5)]))
A = np.array([[B[0,1], B[0,2], B[0,3], B[0,4], B[0,5]], [B[1,1], B[1,2], B[1,3], B[1,4], B[1,5]],[B[2,1], B[2,2], B[2,3], B[2,4], B[2,5]], [B[3,1], B[3,2], B[3,3], B[3,4], B[3,5]], [B[4,1], B[4,2], B[4,3], B[4,4], B[4,5]]])
print(A)
print(np.linalg.matrix_power(A,4))
print(np.linalg.det(A))
print(np.linalg.matrix_power(A,-1))
l, v = np.linalg.eig(A)
print(l)
print(v)
