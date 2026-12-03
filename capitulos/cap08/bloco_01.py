import sympy as sp
A = sp.Matrix([[2, 1], [1, 3], [0, 2]])
b = sp.Matrix([5, 5, 2])
c = sp.Matrix([0, 5, 4])
d = sp.Matrix([5, 5, 3])
n = sp.Matrix([2, -4, 5])
assert A*sp.Matrix([2, 1]) == b
assert A*sp.Matrix([-1, 2]) == c
assert n.T*A == sp.zeros(1, 2)
assert (n.T*d)[0] == 5
assert A.rank() == 2
assert A.row_join(b).rank() == 2
assert A.row_join(d).rank() == 3
print("Compatibilidade e posto verificados")
