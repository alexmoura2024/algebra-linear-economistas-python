import sympy as sp
A = sp.Matrix([[1, 0, 1], [2, 1, 3], [0, 1, 1]])
b = sp.Matrix([4, 13, 5])
d = sp.Matrix([4, 12, 5])
assert A.rank() == 2
assert A.nullspace()[0] == sp.Matrix([-1, -1, 1])
assert A.columnspace() == [A[:, 0], A[:, 1]]
assert A.row_join(b).rank() == 2
assert A.row_join(d).rank() == 3
t = sp.symbols('t', real=True)
s = sp.Matrix([4-t, 5-t, t])
assert A*s == b
assert sp.expand(5*s[0]+4*s[1]+7*s[2]) == 40-2*t
print('posto =', A.rank())
print('nucleo =', A.nullspace())
print('familia de planos =', s.T)
