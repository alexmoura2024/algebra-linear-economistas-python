"""Checagens reprodutíveis do Capítulo 3, sem dependências externas."""
from fractions import Fraction as F

def mv(A, x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def mm(A, B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)

C = ((2, 1, 0), (1, 3, 2))
x = (10,20,5)
assert mv(C,x) == (40,80)
X = ((10,15),(20,10),(5,20))
assert mm(C,X) == ((40,40),(80,85))
A = ((F(1,5), F(1,10)),(F(2,5),F(1,5)))
y = (100,80)
assert mv(A,y) == (28,56)
assert tuple(u-v for u,v in zip(y,mv(A,y))) == (72,24)
p = (20,10)
AT = tuple(zip(*A))
assert mv(AT,p) == (8,4)
assert tuple(u-v for u,v in zip(p,mv(AT,p))) == (12,6)
IBGE = ((F(40000,1000000),F(75729,1000000)),(F(211294,1000000),F(278665,1000000)))
assert mv(IBGE,(100,200)) == (F(191458,10000),F(768624,10000))
S=((F(4,100), F(12,1000)),(F(12,1000),F(9,100)))
w=(F(6,10),F(4,10))
assert sum(a*b for a,b in zip(w,mv(S,w))) == F(3456,100000)
T=((0,12,8),(5,0,10),(7,9,0))
assert tuple(map(sum,T)) == (20,15,16)
assert tuple(map(sum,zip(*T))) == (12,21,18)
assert sum(map(sum,T)) == 51
print('Capítulo 3: verificações matriciais concluídas com sucesso.')
