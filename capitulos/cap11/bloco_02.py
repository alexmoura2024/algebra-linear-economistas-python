import numpy as np
P = np.array([[.8,.3],[.2,.7]])
pi = np.array([.6,.4])
assert np.allclose(P.sum(axis=0), 1)
assert np.allclose(P @ pi, pi)
s = np.linalg.matrix_power(P, 20) @ [1.,0.]
assert np.allclose(s, pi)
C = np.array([[.2,.1],[.1,.25]])
d = np.array([10.,5.])
xstar = np.linalg.solve(np.eye(2)-C, d)
x = np.zeros(2)
for k in range(10):
    x = C @ x + d
assert np.linalg.norm(x-xstar, np.inf) < .0004
print('participacoes:', s, 'producao:', x)
