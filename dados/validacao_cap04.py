"""Auditoria algébrica exata do Capítulo 4 (manuscrito V05).
Executar: python dados/validacao_cap04.py
As matrizes são exemplos didáticos; não representam séries observadas.
"""
import sympy as s

Q=s.Rational
A=s.Matrix([[Q(1,5),Q(1,10)],[Q(3,10),Q(1,5)]])
I=s.eye(2)
M=I-A
L=M.inv()
d=s.Matrix([70,50]); x=L*d
assert M.det()==Q(61,100)
assert L==s.Matrix([[80,10],[30,80]])/61
assert x==s.Matrix([100,100]); assert A*x+d==x
assert A*d==s.Matrix([19,31]); assert A*A*d==s.Matrix([Q(69,10),Q(119,10)])
assert d+A*d+A*A*d==s.Matrix([Q(959,10),Q(929,10)])
assert (x-d-A*d-A*A*d)==s.Matrix([Q(41,10),Q(71,10)])
assert max(abs(l) for l in A.eigenvals()) < 1
assert L*s.Matrix([0,Q(61,10)])==s.Matrix([1,8])
assert L*s.Matrix([Q(61,10),0])==s.Matrix([8,3])
p=s.Matrix([20,10]); v=s.Matrix([13,6]); assert A.T*p+v==p
assert L.T*v==p
Ap=A.copy();Ap[0,1]=Q(11,100); Mp=I-Ap; Lp=Mp.inv();xp=Lp*d
assert Lp==s.Matrix([[800,110],[300,800]])/607
assert xp==s.Matrix([Q(61500,607),Q(61000,607)])
assert xp-x==s.Matrix([Q(800,607),Q(300,607)])
assert L*(Ap-A)*x==s.Matrix([Q(80,61),Q(30,61)])
assert Lp*((Ap-A)*x)==xp-x
E12=s.Matrix([[0,1],[0,0]])
assert L*E12*L==s.Matrix([[2400,6400],[900,2400]])/3721
assert L*E12*x==s.Matrix([Q(8000,61),Q(3000,61)])
Abad=s.Matrix([[Q(1,2),1],[1,Q(1,2)]])
assert (I-Abad).det()==Q(-3,4)
assert (I-Abad).inv()*s.Matrix([10,10])==s.Matrix([-20,-20])
assert max(abs(l) for l in Abad.eigenvals())==Q(3,2)
T=s.Matrix([[1,1,0],[0,1,1],[0,0,2]])
assert T.inv()==s.Matrix([[1,-1,Q(1,2)],[0,1,Q(-1,2)],[0,0,Q(1,2)]])
T2=s.Matrix([[1,2,0],[0,1,3],[0,0,2]])
assert T2.inv()==s.Matrix([[1,-2,3],[0,1,Q(-3,2)],[0,0,Q(1,2)]])
E=s.Matrix([[1,0,0],[-3,1,0],[0,0,1]])
assert E.inv()==s.Matrix([[1,0,0],[3,1,0],[0,0,1]])
assert s.Matrix([[2,1],[1,1]]).inv()==s.Matrix([[1,-1],[-1,2]])
assert s.Matrix([[3,-1],[2,1]]).inv()==s.Matrix([[1,1],[-2,3]])/5
assert s.Matrix([[1,2],[2,4]]).det()==0
assert (s.Matrix([110,120])-A*s.Matrix([110,120]))==s.Matrix([76,63])
eps=Q(1,1000)
Me=s.Matrix([[1,1],[1,1+eps]])
assert Me.inv()*s.Matrix([2,2+eps])==s.Matrix([1,1])
assert Me.inv()*s.Matrix([2,2+2*eps])==s.Matrix([0,2])
assert sum(L[:,1])==Q(90,61)
print('CAPÍTULO 4: 31 grupos de verificações algébricas passaram (SymPy, frações exatas).')
