import numpy as np

u = np.array([1., 2.])
v = np.array([4., 3.])
vhat = (u @ v) / (u @ u) * u
r = v - vhat
print('Projecao:', vhat, 'Residuo:', r)
assert np.allclose(vhat, [2., 4.])
assert np.isclose(u @ r, 0.)
assert np.isclose(v @ v, vhat @ vhat + r @ r)

W = np.diag([1/4, 1/9])
delta = np.array([2., 3.])
print('Distancia padronizada:', np.sqrt(delta @ W @ delta))
assert np.isclose(np.sqrt(delta @ W @ delta), np.sqrt(2.))
