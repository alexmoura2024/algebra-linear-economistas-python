import sympy as sp
import numpy as np
X = sp.Matrix([[1,0,0], [1,1,2],
               [1,2,4], [1,3,6]])
assert X.rank() == 2
assert X*sp.Matrix([0, -2, 1]) == sp.zeros(4, 1)
X0 = X[:, :2]
assert (X0.T*X0).det() == 20

E = np.array([[1., 1.], [1., 1.001]])
print('posto numerico =', np.linalg.matrix_rank(E))
print('condicionamento =', np.linalg.cond(E))
print('valores singulares =', np.linalg.svd(E)[1])
