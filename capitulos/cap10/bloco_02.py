import numpy as np
A = np.array([[2., 1.], [1., 3.]])
C = np.array([[.2, .1], [.1, .25]])
x = np.linalg.solve(A, [4., 4.])
dx = np.linalg.solve(np.eye(2)-C, [10., 5.])
y = np.array([3., 6., 9.])
X = np.ones((3, 1))
beta = np.linalg.lstsq(X, y, rcond=None)[0]
e = y - X @ beta
assert np.allclose(A @ x, [4., 4.])
assert np.allclose(X.T @ e, 0.)
assert np.allclose(dx, [800/59, 500/59])
print(x, dx, e)
