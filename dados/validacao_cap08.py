"""Capitulo 8: verificacoes matematicas exatas dos exemplos e exercicios numericos.
O objetivo nao e validar causalidade, estimacao estatistica ou um modelo empirico.
"""
import sympy as s
R=s.Rational
A=s.Matrix([[2,1],[1,3],[0,2]])
a1,a2=A[:,0],A[:,1]
b=s.Matrix([5,5,2]); c=s.Matrix([0,5,4]); d=s.Matrix([5,5,3]); normal=s.Matrix([2,-4,5])
assert A.rank()==2 and A.nullspace()==[]
assert A*s.Matrix([2,1])==b and A*s.Matrix([-1,2])==c
assert (normal.T*A)==s.zeros(1,2) and normal.dot(d)==5
assert A.row_join(b).rank()==2 and A.row_join(c).rank()==2 and A.row_join(d).rank()==3
assert A.gauss_jordan_solve(b)[0]==s.Matrix([2,1])
assert A.gauss_jordan_solve(c)[0]==s.Matrix([-1,2])
# Exercicio 8.3
M3=s.Matrix([[1,-2,1]])
assert M3*s.Matrix([1,1,1])==s.zeros(1,1)
assert M3*s.Matrix([2,1,0])==s.zeros(1,1)
assert M3.rank()==1 and len(M3.nullspace())==2
# Exercicio 8.5
assert s.Matrix.hstack(s.Matrix([2,1]),s.Matrix([4,2])).rank()==1
assert s.Matrix.hstack(s.Matrix([2,1]),s.Matrix([1,0])).rank()==2
# Exercicio 8.7
B=s.Matrix([[1,1,1],[1,-1,0]])
assert B.rank()==2 and B.nullspace()[0]*(-2)==s.Matrix([1,1,-2])
assert B*s.Matrix([1,1,-2])==s.zeros(2,1)
# Exercicio 8.8
M=s.Matrix([[1,2],[2,4]])
assert M.columnspace()==[s.Matrix([1,2])] and M.nullspace()==[s.Matrix([-2,1])]
# Exercicio 8.14
p=s.Matrix([[3,5]])
assert p*s.Matrix([5,-3])==s.zeros(1,1)
# Exercicio 8.15
one=s.ones(1,3)
assert (one*s.Matrix([5,-3,-2]))[0]==0 and (one*s.Matrix([5,-3,-1]))[0]==1
assert (one*s.Matrix([1,-1,0]))[0]==0 and (one*s.Matrix([1,0,-1]))[0]==0
assert s.Matrix.hstack(s.Matrix([1,-1,0]),s.Matrix([1,0,-1])).rank()==2
# Exercicio 8.16 - 8.17
x=s.Matrix([2,4,6,8]); xc=x-s.ones(4,1)*5
assert xc==s.Matrix([-3,-1,1,3]) and sum(xc)==0
H=s.eye(3)-s.ones(3,3)/3
assert H*H==H and H.T==H and H*s.ones(3,1)==s.zeros(3,1)
assert H*s.Matrix([1,2,3])==s.Matrix([-1,0,1])
# Exercicio 8.18
X=s.Matrix([[1,1,2],[1,2,4],[1,3,6]])
assert X.rank()==2 and X.nullspace()==[s.Matrix([0,-2,1])]
assert X*s.Matrix([0,1,0])==X*s.Matrix([0,-1,1])==s.Matrix([1,2,3])
# Exercicio 8.19
C=s.Matrix([[1,-1,0],[0,1,-1]])
assert C.rank()==2 and C.nullspace()==[s.Matrix([1,1,1])]
t=s.symbols('t',real=True)
assert C*s.Matrix([1+t,t,t])==s.Matrix([1,0])
# Exercicio 8.23
D=s.Matrix([[1,0],[0,1],[1,1]])
y=s.Matrix([2,3,5]); yp=s.Matrix([2,3,6])
assert D*s.Matrix([2,3])==y
assert D.row_join(y).rank()==2 and D.row_join(yp).rank()==3
print('Capitulo 8: exemplos, nucleo/imagem, colinearidade e centragem verificados exatamente.')
