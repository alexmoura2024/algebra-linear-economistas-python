"""Validação exata dos exemplos e exercícios selecionados do Capítulo 9.
Todos os coeficientes econômicos são hipotéticos. Não são dados observados.
"""
import sympy as sp

a1 = sp.Matrix([1, 2, 0]); a2 = sp.Matrix([0, 1, 1]); a3 = a1 + a2
A = sp.Matrix.hstack(a1, a2, a3)
b = sp.Matrix([4, 13, 5]); d = sp.Matrix([4, 12, 5])
assert A == sp.Matrix([[1, 0, 1], [2, 1, 3], [0, 1, 1]])
assert A.rank() == 2
assert A.nullspace() == [sp.Matrix([-1, -1, 1])]
assert A.columnspace() == [a1, a2]
assert A.row_join(b).rank() == 2 and A.row_join(d).rank() == 3
assert A * sp.Matrix([4, 5, 0]) == b
for t in [-1, 0, 1, 2, 4, 5]:
    s = sp.Matrix([4-t, 5-t, t])
    assert A * s == b
    assert all(x >= 0 for x in s) == (0 <= t <= 4)
assert A*sp.Matrix([2,3,2]) == b
assert sp.Matrix([[5, 4, 7]])*sp.Matrix([2,3,2]) == sp.Matrix([36])
assert A*sp.Matrix([1,-1,0]) == a1-a2
assert not (6 == 2*2+1)

M = sp.Matrix([[1,2,3],[2,4,6],[0,1,1]])
assert M.rank() == 2
assert M[:,2] == M[:,0] + M[:,1]
assert M.rowspace() == [sp.Matrix([[1,2,3]]), sp.Matrix([[0,1,1]])]
N = sp.Matrix([[1,2,3],[0,1,1]])
assert N.rank() == 2 and N.nullspace() == [sp.Matrix([-1,-1,1])]

P = sp.Matrix([[1,1],[1,-1]])
assert P.det() == -2
assert P.inv()*sp.Matrix([7,3]) == sp.Matrix([5,2])
assert P.inv()*sp.Matrix([9,5]) == sp.Matrix([7,2])
T = sp.Matrix([[1,0,1],[0,1,1],[0,0,1]])
assert T.det() == 1

X = sp.Matrix([[1,0,0],[1,1,2],[1,2,4],[1,3,6]])
X0 = X[:,:2]
y = sp.Matrix([1,2,3,4])
assert X.rank() == 2 and X.nullspace() == [sp.Matrix([0,-2,1])]
assert X0.T * X0 == sp.Matrix([[4,6],[6,14]])
assert (X0.T*X0).det() == 20
assert X0*sp.Matrix([1,1]) == y
assert X*sp.Matrix([1,1,0]) == y and X*sp.Matrix([1,-1,1]) == y

eps = sp.Rational(1, 1000)
Me = sp.Matrix([[1,1],[1,1+eps]])
assert Me.det() == eps
assert Me.inv()*sp.Matrix([2,2+eps]) == sp.Matrix([1,1])
assert Me.inv()*sp.Matrix([2,2+2*eps]) == sp.Matrix([0,2])
C = sp.Matrix([[1,-1,0],[0,1,-1]])
assert C.rank() == 2 and C.nullspace() == [sp.Matrix([1,1,1])]
print('Capítulo 9: testes simbólicos aprovados.')
