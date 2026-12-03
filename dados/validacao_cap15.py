"""Validação algébrica Cap 15 — exata e dados históricos."""
from sympy import Matrix, Rational, diag
import numpy as np
from analise_mqo_v16 import regressao_didatica_exata, regressao_longley
X,y,beta,e,H=regressao_didatica_exata()
assert X.T*X==Matrix([[4,6],[6,14]]) and X.T*y==Matrix([9,18])
assert X.T*e==Matrix([0,0])
assert H.T==H and H*H==H and H.trace()==2
assert list((X*beta).T)==[Rational(9,10),Rational(9,5),Rational(27,10),Rational(18,5)]
SSE=(e.T*e)[0];Ybar=sum(y)/4
SST=sum((yi-Ybar)**2 for yi in y)
assert SSE==Rational(7,10) and SST==Rational(19,4)
assert 1-SSE/SST==Rational(81,95)
assert Rational(7,20)*(X.T*X).inv()==Matrix([[Rational(49,200),-Rational(21,200)],[-Rational(21,200),Rational(7,100)]])
assert sum(e)==0 and sum([X[i,1]*e[i] for i in range(4)])==0
# Weighted example
X3=Matrix([[1,0],[1,1],[1,2]]);y3=Matrix([1,2,2]);W=diag(1,1,2)
assert (X3.T*W*X3).inv()*X3.T*W*y3==Matrix([Rational(13,11),Rational(5,11)])
assert (X3.T*X3+diag(0,1)).inv()*X3.T*y3==Matrix([Rational(4,3),Rational(1,3)])
# singular: min-norm solution via pseudoinverse
Xs=Matrix([[1,1],[1,1],[1,1]])
assert Xs.pinv()*Matrix([1,2,3])==Matrix([1,1])
# Longley historical, reproduced
actual=regressao_longley()
assert abs(actual['R2']-0.9806546258011051)<1e-12
# FWL via synthetic full-rank example
Z=np.column_stack([np.ones(5),np.arange(5)])
x=np.array([1.,0.,-1.,1.,0.]);yy=np.array([1.,2.,1.,2.,5.])
M=np.eye(5)-Z@np.linalg.inv(Z.T@Z)@Z.T
partial=(x@M@yy)/(x@M@x)
full=np.linalg.lstsq(np.column_stack([Z,x]),yy,rcond=None)[0][-1]
assert abs(partial-full)<1e-12
print('Capítulo 15: MQO exato, ridge, WLS, projeção, Longley e FWL — OK')
