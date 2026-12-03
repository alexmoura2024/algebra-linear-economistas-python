import sympy as sp
r = sp.Rational
A = sp.Matrix([[1,r(1,5)], [r(1,10),r(9,10)]])
V = sp.Matrix([[2,1],[1,-1]])
D = sp.diag(r(11,10),r(4,5))
x0 = sp.Matrix([3,0])
assert A*V == V*D
assert A == V*D*V.inv()
assert V.inv()*x0 == sp.Matrix([1,1])
assert A**2*x0 == sp.Matrix([r(153,50),r(57,100)])
print(A.eigenvals())
print('x(3) =', A**3*x0)
