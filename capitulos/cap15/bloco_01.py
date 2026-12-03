import sympy as s
X = s.Matrix([[1,0],[1,1],[1,2],[1,3]])
y = s.Matrix([1,2,2,4])
b = (X.T*X).LUsolve(X.T*y)
e = y-X*b
assert X.T*e == s.zeros(2,1)
print(b, e, (e.T*e)[0])
