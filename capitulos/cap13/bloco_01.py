import numpy as np
# Recorte historico, IBGE 2015, Tabela 14
A = np.array([[.040534,.000525,.076449],
              [.001103,.054401,.042078],
              [.206423,.110895,.273069]])
I = np.eye(3)
d = np.array([100.,80.,120.])  # hipotetico
x = np.linalg.solve(I-A, d)
L = np.linalg.solve(I-A, I)
q = np.linalg.norm(A, 1)
assert q < 1 and np.allclose(x, A @ x + d)
shock = np.array([0.,0.,10.])
print(x, L.sum(axis=0))
print(shock, A @ shock, (L-I-A) @ shock)
