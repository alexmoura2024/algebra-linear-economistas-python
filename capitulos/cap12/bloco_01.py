import sympy as sp
H = sp.Matrix([[4,2],[2,4]])
Q = sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
D = sp.diag(6,2)
assert Q.T*Q == sp.eye(2)
assert Q.T*H*Q == D
b = sp.Matrix([10,8])
x = H.LUsolve(b)
f = (x.T*H*x)[0]/2 - (b.T*x)[0]
assert x == sp.Matrix([2,1]) and f == -14
print('otimo:', x, 'objetivo:', f)
