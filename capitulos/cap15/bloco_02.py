import numpy as np
X = np.column_stack([np.ones(4), np.arange(4)])
y = np.array([1,2,2,4])
Q, R = np.linalg.qr(X)
b = np.linalg.solve(R, Q.T @ y)
assert np.allclose(b, np.linalg.lstsq(X,y,rcond=None)[0])
Z = np.ones((3,2))
c = np.linalg.lstsq(Z,[1,2,3],rcond=None)[0]
assert np.allclose(c, [1,1])
print(b, c, np.linalg.matrix_rank(Z))
