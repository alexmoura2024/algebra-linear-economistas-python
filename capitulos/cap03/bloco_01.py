import numpy as np

C = np.array([[2, 1, 0], [1, 3, 2]])
x = np.array([10, 20, 5])
r = C @ x
print("Recursos:", r)
assert np.array_equal(r, [40, 80])

A = np.array([[.2, .1], [.4, .2]])
y = np.array([100., 80.])
d = y - A @ y
p = np.array([20., 10.])
v = p - A.T @ p

print("Demanda final:", d)
print("Valor adicionado:", v)
print("Residuo de producao:", y - (A @ y + d))
assert np.allclose(d, [72., 24.])
assert np.allclose(v, [12., 6.])
assert np.allclose(A @ y + d, y)
