import numpy as np

A = np.array([[.2, .1], [.3, .2]])
I = np.eye(2)
d = np.array([70., 50.])
x = np.linalg.solve(I - A, d)
assert np.allclose(x, [100., 100.])
assert np.all(x >= 0)

choque = np.array([0., 6.1])
dx = np.linalg.solve(I - A, choque)
assert np.allclose(dx, [1., 8.])

Ap = A.copy()
Ap[0, 1] += .01
xp = np.linalg.solve(I - Ap, d)
assert np.allclose((I - Ap) @ xp, d)

residuo = (I - A) @ x - d
print("Producao base:", x)
print("Choque de demanda:", dx)
print("Mudanca tecnologica:", xp - x)
print("Norma do residuo:", np.linalg.norm(residuo))
print("Condicionamento:", np.linalg.cond(I - A))
