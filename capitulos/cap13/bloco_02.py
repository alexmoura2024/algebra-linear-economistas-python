import numpy as np
A = np.array([[.2,.1],[.3,.2]])
I = np.eye(2)
d = np.array([70.,50.])
x = np.linalg.solve(I-A, d)
H = np.array([[.001,0.],[0.,0.]])
L = np.linalg.solve(I-A, I)
exact = np.linalg.solve(I-A-H, d) - x
approx = L @ H @ x
q = np.linalg.norm(A, 1)
S = sum(np.linalg.matrix_power(A,k)
        for k in range(9))
assert np.linalg.norm(L-S,1) <= q**9/(1-q)
print(exact, approx, exact-approx)
