import numpy as np
from scipy.optimize import linprog
A = np.array([[1,2],[3,1]])
b, c = np.array([8,9]), np.array([5,4])
r = linprog(-c,A_ub=A,b_ub=b,bounds=(0,None),method='highs')
assert r.success, r.message
x, lam = r.x, -r.ineqlin.marginals
assert np.all(x >= -1e-8) and np.all(b-A@x >= -1e-8)
assert np.all(lam >= -1e-8) and np.all(A.T@lam-c >= -1e-8)
assert np.isclose(c@x,b@lam,rtol=0,atol=1e-8)
print(x, lam, c@x)
