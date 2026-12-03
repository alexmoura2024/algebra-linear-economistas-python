"""Laboratório didático do Capítulo 16: PL, dualidade, KKT, carteira e sensibilidade.
Requisitos: numpy, scipy, sympy. Tudo usa parâmetros *hipotéticos* do texto.
"""
import numpy as np
from scipy.optimize import linprog, minimize

A=np.array([[1.,2.],[3.,1.]])
b=np.array([8.,9.]);c=np.array([5.,4.])
r=linprog(-c,A_ub=A,b_ub=b,bounds=[(0,None),(0,None)],method='highs')
assert r.success,r.message
x=r.x; v=-r.fun
# SciPy reporta marginais de minimização -c; sinais invertidos para problema primal max.
lam=-r.ineqlin.marginals
assert np.all(x>=-1e-9) and np.all(A@x<=b+1e-9)
assert np.all(lam>=-1e-9) and np.all(A.T@lam>=c-1e-9)
assert np.isclose(c@x,b@lam)
print('PL: x* =',x,'lucro=',v,'folgas=',b-A@x,'multiplicadores=',lam)

fun=lambda z:(z[0]-2)**2+2*(z[1]-1)**2
jac=lambda z:np.array([2*(z[0]-2),4*(z[1]-1)])
quad=minimize(fun,[.7,.6],jac=jac,method='SLSQP',bounds=[(0,None),(0,None)],
              constraints=[{'type':'ineq','fun':lambda z:2-z[0]-z[1],
                            'jac':lambda z:np.array([-1.,-1.])}],
              options={'ftol':1e-13,'maxiter':1000})
assert quad.success,quad.message
z=quad.x;lam_q=4/3
assert np.linalg.norm(z-np.array([4/3,2/3]))<1e-6
assert np.isclose(fun(z),2/3,atol=1e-9)
assert np.linalg.norm(jac(z)+lam_q*np.ones(2))<1e-5
print('QP: x*=',z,'f*=',fun(z),'lambda=',lam_q)

sigma=np.array([[4.,1.],[1.,2.]])
w=np.linalg.solve(sigma,np.ones(2));w/=w.sum()
assert np.allclose(w,[.25,.75])
print('Carteira: w*=',w,'variancia=',w@sigma@w)

for b1 in [8,9]:
 r1=linprog(-c,A_ub=A,b_ub=[b1,9],bounds=[(0,None)]*2,method='highs')
 assert r1.success
 print(f'capacidade b1={b1}: x={r1.x}, margem={-r1.fun}')

for eps in [.1,.01,.001]:
 a=np.array([[1,1],[1,1+eps]],float)
 exact=np.ones(2)
 bb=a@exact
 pert=np.linalg.solve(a,bb+np.array([0.,1e-5]))
 assert np.allclose(pert-exact,[-1e-5/eps,1e-5/eps],atol=1e-9)
 print(f'eps={eps:g}: cond2={np.linalg.cond(a):.3g}, dx={pert-exact}')
print('Laboratório V17: resultados e certificados verificados')
