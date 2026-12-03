import numpy as np
P = np.array([[16,3,4],[3,14,5],[1,3,11]])/20
p = np.array([.5,.3,.2])
pi = np.array([39,32,15])/86
q = max(np.abs(P[:,j]-P[:,k]).sum()/2
        for j in range(3) for k in range(3))
e0 = np.abs(p-pi).sum()
for t in range(1,11):
    p = P @ p
    err = np.abs(p-pi).sum()
    assert err <= q**t*e0 + 1e-12
print(q, p, err)
