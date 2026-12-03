import sympy as sp
A = sp.Matrix([[2, 1], [1, 3]])
B = sp.Matrix([[1, 1, 0], [0, 1, 1]])
assert A.det() == 5
assert B.rank() == 2
assert B * sp.Matrix([1, -1, 1]) == sp.zeros(2, 1)
assert B.rank() + len(B.nullspace()) == 3
x = A.LUsolve(sp.Matrix([4, 4]))
assert x == sp.Matrix([sp.Rational(8, 5),
                       sp.Rational(4, 5)])
print("Posto e tecnologia verificados.")
