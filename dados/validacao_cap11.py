"""Certificação algébrica seletiva do Capítulo 11.
Não é auditoria pedagógica/estatística independente; todos os exemplos são hipotéticos.
"""
import sympy as s
R=s.Rational
A=s.Matrix([[1,R(1,5)],[R(1,10),R(9,10)]])
v1=s.Matrix([2,1]);v2=s.Matrix([1,-1]);V=s.Matrix.hstack(v1,v2)
assert A.trace()==R(19,10) and A.det()==R(22,25)
assert A.charpoly().as_expr().subs(A.charpoly().gen,s.Symbol('x'))!=None
assert A*v1==R(11,10)*v1 and A*v2==R(4,5)*v2
assert V.det()==-3
assert V.inv()==s.Matrix([[R(1,3),R(1,3)],[R(1,3),-R(2,3)]])
assert V*s.diag(R(11,10),R(4,5))*V.inv()==A
x0=s.Matrix([3,0]); traj=[A**t*x0 for t in range(4)]
assert traj == [s.Matrix([3,0]),s.Matrix([3,R(3,10)]),s.Matrix([R(153,50),R(57,100)]),s.Matrix([R(1587,500),R(819,1000)])]
F=s.Matrix([[R(4,5),R(1,5)],[R(1,10),R(7,10)]])
assert set(F.eigenvals().keys())=={R(9,10),R(3,5)}
N=s.Matrix([[3,1],[0,3]])
assert N.eigenvals()=={s.Integer(3):2} and len((N-3*s.eye(2)).nullspace())==1
B=s.Matrix([[2,1],[1,2]])
assert set(B.eigenvals().keys())=={s.Integer(3),s.Integer(1)}
J=s.Matrix([[1,1],[0,1]])
for t in range(12): assert J**t==s.Matrix([[1,t],[0,1]])
p=R(4)
plist=[p]
for i in range(3):p=12-R(3,5)*p;plist.append(p)
assert plist==[4,R(48,5),R(156,25),R(1032,125)]
P=s.Matrix([[R(4,5),R(3,10)],[R(1,5),R(7,10)]])
pi=s.Matrix([R(3,5),R(2,5)]);st=s.Matrix([1,0])
assert P*pi==pi and set(P.eigenvals().keys())=={s.Integer(1),R(1,2)}
assert [P**t*st for t in range(4)]==[s.Matrix([1,0]),s.Matrix([R(4,5),R(1,5)]),s.Matrix([R(7,10),R(3,10)]),s.Matrix([R(13,20),R(7,20)])]
for t in range(12):assert P**t*st==pi+R(2,5)*R(1,2)**t*s.Matrix([1,-1])
C=s.Matrix([[R(1,5),R(1,10)],[R(1,10),R(1,4)]])
d=s.Matrix([10,5]);xstar=(s.eye(2)-C).inv()*d
assert C.trace()==R(9,20) and C.det()==R(1,25)
assert set(C.eigenvals().keys())=={(9+s.sqrt(17))/40,(9-s.sqrt(17))/40}
assert xstar==s.Matrix([R(800,59),R(500,59)])
assert C*d+d==s.Matrix([R(25,2),R(29,4)])
Sig=s.Matrix([[4,2],[2,4]])
assert set(Sig.eigenvals().keys())=={s.Integer(6),s.Integer(2)}
print('CAP11: testes simbólicos OK — autovalores, recorrências, Markov, Leontief, PCA, Jordan.')
