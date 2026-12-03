"""Validação exata do Capítulo 14, versão V15 — matrizes SEM dados empíricos."""
import sympy as sp
p=sp.Rational
P=sp.Matrix([[p(4,5),p(3,20),p(1,5)],
             [p(3,20),p(7,10),p(1,4)],
             [p(1,20),p(3,20),p(11,20)]])
p0=sp.Matrix([p(1,2),p(3,10),p(1,5)])
pi=sp.Matrix([p(39,86),p(16,43),p(15,86)])
assert [sum(P[:,j]) for j in range(3)]==[1,1,1]
assert P*p0==sp.Matrix([p(97,200),p(67,200),p(9,50)])
assert P**2*p0==sp.Matrix([p(1897,4000),p(1409,4000),p(347,2000)])
assert (P**2)[0,2]==p(123,400)
assert (P**3)[0,0]==p(4733,8000)
assert (P*pi)==pi and sum(pi)==1
assert set(P.eigenvals())=={1,p(21,40)+sp.sqrt(17)/40,p(21,40)-sp.sqrt(17)/40}
assert sum(abs(a) for a in P*p0-pi)==p(319,4300)
assert sum(abs(a) for a in P**2*p0-pi)==p(3571,86000)
R=sp.Matrix([[p(9,10),p(3,10)],[p(1,10),p(7,10)]])
assert R*sp.Matrix([p(3,4),p(1,4)])==sp.Matrix([p(3,4),p(1,4)])
G=sp.Matrix([[p(7,10),p(3,25),p(1,20)],
             [p(1,4),p(73,100),p(1,4)],
             [p(1,20),p(3,20),p(7,10)]])
q=sp.Matrix([p(2,5),p(7,20),p(1,4)])
assert [sum(G[:,j]) for j in range(3)]==[1,1,1]
assert G*q==sp.Matrix([p(669,2000),p(209,500),p(99,400)])
assert 1-sum(q[j]*G[j,j] for j in range(3))==p(579,2000)
t=sp.symbols('t'); Pt=P.copy();Pt[0,2]=t;Pt[2,2]=p(3,4)-t
v=sp.Matrix([(24*t+3)/(36*t+10),(12*t+4)/(36*t+10),3/(36*t+10)])
assert sp.simplify(Pt*v-v)==sp.zeros(3,1)
assert [sp.simplify(x.subs(t,p(1,4))) for x in v]==[p(9,19),p(7,19),p(3,19)]
assert [sp.simplify(x.subs(t,p(1,5))) for x in v]==list(pi)
Q=(sp.eye(3)+P)/2
assert Q*pi==pi
print('Validação Capítulo 14: P, P^2, P^3, espectro, pi, G, sensibilidade e Q — OK')
