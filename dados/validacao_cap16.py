"""Validação matemática simbólica e numérica: Capítulo 16, sem dados externos."""
import sympy as s
from pathlib import Path
from scipy.optimize import linprog
import numpy as np
R=s.Rational
A=s.Matrix([[1,2],[3,1]]); c=s.Matrix([5,4]); b=s.Matrix([8,9]);x=s.Matrix([2,3]); lam=s.Matrix([R(7,5),R(6,5)])
assert A*x==b and A.T*lam==c and (c.T*x)[0]==22 and (b.T*lam)[0]==22
assert A.inv()==s.Matrix([[-R(1,5),R(2,5)],[R(3,5),-R(1,5)]])
b1,b2=s.symbols('b1 b2', real=True)
xx=A.inv()*s.Matrix([b1,b2]);value=s.factor((c.T*xx)[0]);assert xx==s.Matrix([(2*b2-b1)/5,(3*b1-b2)/5])
assert s.simplify(value-R(7,5)*b1-R(6,5)*b2)==0
assert xx.subs({b1:9,b2:9})==s.Matrix([R(9,5),R(18,5)])
# PL cost example: costs=3x+5y, >= resources
assert s.Matrix([[2,1],[1,3]]).inv()*s.Matrix([8,9])==s.Matrix([3,2])
assert (s.Matrix([3,5]).T*s.Matrix([3,2]))[0]==19
# LP cap x2<=2
assert (s.Matrix([5,4]).T*s.Matrix([R(7,3),2]))[0]==R(59,3)
# Quadratic KKT f=(x-2)^2+2(y-1)^2 with x+y<=2
u,v,l=s.symbols('u v l',real=True)
f=(u-2)**2+2*(v-1)**2
q=s.solve([s.diff(f,u)+l,s.diff(f,v)+l,u+v-2],[u,v,l],dict=True)
assert len(q)==1 and q[0]=={u:R(4,3),v:R(2,3),l:R(4,3)}
assert f.subs(q[0])==R(2,3)
t=s.symbols('t',positive=True)
xs=s.Matrix([2*t/3,t/3]); vv=s.simplify(f.subs({u:xs[0],v:xs[1]}))
assert s.simplify(vv-R(2,3)*(3-t)**2)==0
assert s.simplify(s.diff(vv,t)+R(4,3)*(3-t))==0
# quadratic portfolio
S=s.Matrix([[4,1],[1,2]]);assert S.det()==7 and S[0,0]>0
w=S.inv()*s.ones(2,1);w=w/sum(w)
assert w==s.Matrix([R(1,4),R(3,4)]) and (w.T*S*w)[0]==R(7,4)
# simplex finite example
rr=linprog([-5,-4],A_ub=np.array(A).astype(float),b_ub=[8,9],bounds=(0,None),method='highs')
assert rr.success and np.allclose(rr.x,[2,3]) and np.isclose(rr.fun,-22)
# file checks
root=Path(__file__).resolve().parent.parent
figs=['lp_regiao_viavel.pdf','preco_sombra_sensibilidade.pdf','dual_precos_sombra.pdf',
      'quadratica_curvas_nivel.pdf','kkt_gradientes.pdf','carteira_variancia.pdf',
      'condicionamento_perturbacao.pdf','linear_versus_quadratico.pdf']
assert all((root/'figuras/cap16_otimizacao'/f).stat().st_size>5000 for f in figs)
print('V17 Capítulo 16: 8 figuras e validações algébricas/númericas OK')
