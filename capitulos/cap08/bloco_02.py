import sympy as sp
X = sp.Matrix([[1, 1, 2], [1, 2, 4], [1, 3, 6]])
assert X*sp.Matrix([0, -2, 1]) == sp.zeros(3, 1)
assert X.rank() == 2
m = 4
um = sp.ones(m, 1)
H = sp.eye(m) - um*um.T/m
x = sp.Matrix([2, 4, 6, 8])
assert H*H == H and H.T == H
assert H*um == sp.zeros(m, 1)
assert H*x == sp.Matrix([-3, -1, 1, 3])
print("Nucleo e projecao verificados")
