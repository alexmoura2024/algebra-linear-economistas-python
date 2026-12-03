import numpy as np
from scipy.optimize import minimize, LinearConstraint
f = lambda x: (x[0]-2)**2 + 2*(x[1]-1)**2
grad = lambda x: np.array([2*(x[0]-2),4*(x[1]-1)])
r = minimize(f,[.5,.5],jac=grad,method='SLSQP',
    bounds=[(0,None)]*2,constraints=LinearConstraint([[1,1]],-np.inf,2),
    options={'ftol':1e-12})
assert r.success, r.message
x, lam = r.x, 4/3
assert np.all(x >= -1e-8) and x.sum() <= 2+1e-8
assert np.linalg.norm(grad(x)+lam) < 1e-5
assert abs(lam*(x.sum()-2)) < 1e-8
assert np.isclose(f(x),2/3,rtol=0,atol=1e-8)
print(x, f(x), lam)
