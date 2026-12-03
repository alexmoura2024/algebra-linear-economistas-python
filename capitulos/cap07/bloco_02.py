import numpy as np

X = np.array([[1., 1.], [1., 2.], [1., 3.]])
y = np.array([2., 3., 5.])
beta, *_ = np.linalg.lstsq(X, y, rcond=None)
r = y - X @ beta
print('Coeficientes:', beta)
print('Soma dos quadrados dos residuos:', r @ r)
assert np.allclose(beta, [1/3, 3/2])
assert np.allclose(X.T @ r, [0., 0.])
assert np.isclose(r @ r, 1/6)
