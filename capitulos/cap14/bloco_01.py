import sympy as s
P = s.Matrix([[16,3,4],[3,14,5],[1,3,11]])/20
p0 = s.Matrix([5,3,2])/10
A = P-s.eye(3)
A[2,:] = s.ones(1,3)
pi = A.LUsolve(s.Matrix([0,0,1]))
assert P*pi == pi and sum(pi) == 1
print(P*p0, P**2*p0, pi)
print(P.charpoly().as_expr().factor())
