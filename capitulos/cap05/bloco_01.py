import sympy as sp
import numpy as np

M = sp.Matrix([[2, 1], [1, 3]])
b = sp.Matrix([80, 90])
D = M.det()

solucao = []
for j in range(2):
    Aj = M.copy()
    Aj[:, j] = b
    solucao.append(Aj.det() / D)

x = sp.Matrix(solucao)
assert M * x == b
assert x == M.LUsolve(b)
print("Determinante:", D)
print("Solucao por Cramer:", list(x))

eps = 0.001
D1 = np.diag([eps, eps])
D2 = np.diag([1.0, eps])
print("Condicao D1:", np.linalg.cond(D1))
print("Condicao D2:", np.linalg.cond(D2))
