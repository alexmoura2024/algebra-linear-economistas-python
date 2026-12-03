"""Verificacoes algebraicas exatas e semiexatas do capitulo 7 (dados sinteticos)."""
import sympy as s
u=s.Matrix([1,2]); v=s.Matrix([4,3]); W=s.diag(s.Rational(1,4),s.Rational(1,9))
p = u*(u.dot(v)/u.dot(u)); r=v-p
assert p==s.Matrix([2,4]) and r==s.Matrix([2,-1]) and r.dot(u)==0
assert (v.dot(v))==(p.dot(p)+r.dot(r))==25
assert (s.Matrix([2,3]).T*W*s.Matrix([2,3]))[0]==2
assert s.Matrix([2,-1,3]).dot(s.Matrix([1,4,-2])) == -8
assert s.Matrix([2,-1,1]).dot(s.Matrix([1,3,1]))==0

xs=s.Matrix([1,2,3]); ys=s.Matrix([3,2,1]); xcent=xs-s.ones(3,1)*2; ycent=ys-s.ones(3,1)*2
assert xs.dot(ys)==10 and xs.dot(xs)==14 and ys.dot(ys)==14 and xcent.dot(ycent)==-2
S=s.Matrix([[4,2],[2,4]]); delta=s.Matrix([2,0]); assert (delta.T*S.inv()*delta)[0]==s.Rational(4,3)
assert sorted(S.eigenvals()) == [2,6]
x=s.Matrix([1,2,3]); y=s.Matrix([2,4,5]); b=x.dot(y)/x.dot(x); e=y-b*x
assert b==s.Rational(25,14) and x.dot(e)==0 and e.dot(e)==s.Rational(5,14)
X=s.Matrix([[1,1],[1,2],[1,3]]); y=s.Matrix([2,3,5]); bhat=(X.T*X).inv()*X.T*y; er=y-X*bhat
assert bhat==s.Matrix([s.Rational(1,3),s.Rational(3,2)])
assert (X.T*er)==s.zeros(2,1) and er.dot(er)==s.Rational(1,6)
C=s.Matrix([[4,1],[1,9]]); w=s.Matrix([s.Rational(3,5),s.Rational(2,5)])
assert (w.T*C*w)[0]==s.Rational(84,25) # 3.36
Q=s.Matrix.hstack(x,2*x)
assert (Q.T*Q).det()==0 and Q*s.Matrix([1,0])==Q*s.Matrix([-1,1])
print('Capitulo 7: verificacoes exatas das aplicacoes concluidas.')
