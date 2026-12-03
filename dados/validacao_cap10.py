#!/usr/bin/env python3
"""Certificacao simbolica de afirmacoes e gabaritos do Capitulo 10 (SymPy)."""
import sympy as s

e1,e2=s.eye(2).columnspace()
M=s.Matrix([[2,-1],[1,3]])
assert M*e1==s.Matrix([2,1])
assert M*e2==s.Matrix([-1,3])
assert M*s.Matrix([3,-2])==s.Matrix([8,-3])

shear=s.Matrix([[1,1],[0,1]])
rot=s.Matrix([[0,-1],[1,0]])
ref=s.diag(1,-1)
assert shear.det()==rot.det()==1 and ref.det()==-1
assert rot.T*rot==s.eye(2)
assert s.diag(3,s.Rational(1,2)).det()==s.Rational(3,2)
P=s.Matrix([[1,1],[0,0]])
assert P**2==P and P.rank()==1 and P.nullspace()==[s.Matrix([-1,1])]
assert P*s.Matrix([3,2])==P*s.Matrix([4,1])

T=s.Matrix([[1,1,0],[0,1,1]])
assert T.rank()==2 and T.nullspace()==[s.Matrix([1,-1,1])]
A=s.Matrix([[2,1],[1,3]])
assert A.det()==5 and A*s.Matrix([2,1])==s.Matrix([5,5])
assert A.inv()*s.Matrix([4,4])==s.Matrix([s.Rational(8,5),s.Rational(4,5)])
assert A.inv()*s.Matrix([1,4])==s.Matrix([s.Rational(-1,5),s.Rational(7,5)])
assert A*s.Matrix([2,1])==s.Matrix([5,5])
assert 2*abs(A.det())==10

price=s.diag(3,s.Rational(3,2)); q=s.Matrix([2,3]); rev=price*q
assert rev==s.Matrix([6,s.Rational(9,2)]) and sum(rev)==s.Rational(21,2)
assert s.Matrix([[3,s.Rational(3,2)]]).nullspace()==[s.Matrix([s.Rational(-1,2),1])]

ones=s.ones(3,1);H=s.eye(3)-ones*ones.T/3
assert H**2==H and H.T==H and H.rank()==2
assert H*s.Matrix([3,6,9])==s.Matrix([-3,0,3])

B=s.Matrix([[1,1],[0,1]]);D=s.diag(2,1); x=s.Matrix([1,1])
assert D*B!=B*D and D*B*x==s.Matrix([4,1]) and B*D*x==s.Matrix([3,1])

C=s.Matrix([[s.Rational(1,5),s.Rational(1,10)],
            [s.Rational(1,10),s.Rational(1,4)]])
L=(s.eye(2)-C).inv()
assert L==s.Matrix([[75,10],[10,80]])/59
assert L*s.Matrix([10,5])==s.Matrix([s.Rational(800,59),s.Rational(500,59)])
assert max(sum(abs(C[i,j]) for j in range(2)) for i in range(2))==s.Rational(7,20)
assert s.eye(2)-C==L.inv()

X=s.ones(3,1);Y=s.Matrix([3,6,9]);PX=X*(X.T*X).inv()*X.T
assert PX*Y==s.Matrix([6,6,6])
assert X.T*(Y-PX*Y)==s.zeros(1,1)
print('Capitulo 10: todas as verificacoes simbolicas passaram.')
