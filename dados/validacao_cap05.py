"""Validacao exata de exemplos e problemas do Capitulo 5 (V06)."""
import sympy as s
M=s.Matrix([[2,1],[1,3]])
b=s.Matrix([80,90])
assert M.det()==5
assert M.LUsolve(b)==s.Matrix([30,20])
assert [M.copy().subs({}).det()] == [5]
for j,detj in enumerate([150,100]):
    Aj=M.copy(); Aj[:,j]=b
    assert Aj.det()==detj
M3=s.Matrix([[2,1,0],[1,2,1],[0,1,2]])
assert M3.det()==4
assert M3.cofactor(0,1)==-2
assert (2*M3).det()==32
assert (M3.T).det()==4
assert (M3*M3).det()==16
B=s.Matrix([[1,1,0],[2,3,1],[1,0,2]])
assert B.det()==3
T=s.Matrix([[2,7,1],[0,-1,5],[0,0,4]])
assert T.det()==-8
N=s.Matrix([[1,2],[0,4]])
assert (M*N).det()==20
assert M*N==s.Matrix([[2,8],[1,14]])
R=s.Matrix([[1,1,0],[0,2,1],[1,0,3]])
assert R.det()==7 and R*s.Matrix([10,20,30])==s.Matrix([30,70,100])
market=s.Matrix([[2,1],[-3,1]]); marketb=s.Matrix([100,20])
assert market.det()==5
assert market.LUsolve(marketb)==s.Matrix([16,68])
t=s.symbols('t', real=True)
A=s.Matrix([[s.Rational(1,5),t],[s.Rational(3,10),s.Rational(1,5)]])
I=s.eye(2); D=(I-A).det()
assert s.simplify(D-(s.Rational(16,25)-s.Rational(3,10)*t))==0
assert s.solve(D,t)==[s.Rational(32,15)]
d=s.Matrix([70,50])
x=(I-A).inv()*d
assert s.simplify(x[0]-(56+50*t)/D)==0
assert s.simplify(x[1]-61/D)==0
assert x.subs(t,s.Rational(1,10))==s.Matrix([100,100])
assert D.subs(t,s.Rational(1,10))==s.Rational(61,100)
assert D.subs(t,s.Rational(11,100))==s.Rational(607,1000)
assert (D.subs(t,s.Rational(11,100))-D.subs(t,s.Rational(1,10)))==-s.Rational(3,1000)
assert x.subs(t,3)==s.Matrix([-s.Rational(10300,13),-s.Rational(3050,13)])
Astar=(I-A).subs(t,s.Rational(32,15))
assert (s.Matrix([[3,8]])*Astar)==s.Matrix([[0,0]])
assert (s.Matrix([[3,8]])*d)==s.Matrix([610])
D1=s.diag(s.Rational(1,1000),s.Rational(1,1000))
D2=s.diag(1,s.Rational(1,1000))
assert D1.det()==s.Rational(1,10**6)
assert D2.det()==s.Rational(1,1000)
assert (D1.inv()).norm() > 0  # existencia das inversas
assert s.Matrix([[1,2],[2,4]]).rank()==1
print('CAPÍTULO 5: verificações de exemplos, parâmetros e exercícios concluídas (SymPy).')
