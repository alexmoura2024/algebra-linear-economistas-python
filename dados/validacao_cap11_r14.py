import sympy as sp
import numpy as np
r=sp.Rational
checks=0
def test(label,cond):
 global checks
 assert cond,label
 checks+=1; print('PASS:',label)
A=sp.Matrix([[1,r(1,5)],[r(1,10),r(9,10)]])
V=sp.Matrix([[2,1],[1,-1]]); D=sp.diag(r(11,10),r(4,5)); x0=sp.Matrix([3,0]); l=sp.symbols('l')
test('polinomio caracteristico',sp.expand(A.charpoly(l).as_expr()-(l-r(11,10))*(l-r(4,5)))==0)
test('equacao propria e base',A*V==V*D and V.det()!=0)
test('coeficientes modais',V.inv()*x0==sp.Matrix([1,1]))
test('trajetoria exata',all(A**t*x0==V*D**t*sp.Matrix([1,1]) for t in range(12)))
test('x2 exato',A**2*x0==sp.Matrix([r(153,50),r(57,100)]))
B=sp.Matrix([[0,-r(1,2)],[r(1,2),0]])
test('rotacao complexa',B.eigenvals()=={-sp.I/2:1,sp.I/2:1} and B**4==sp.eye(2)/16)
J=sp.Matrix([[1,1],[0,1]]); M=sp.Matrix([[r(1,2),4],[0,r(1,2)]])
test('multiplicidade de J',J.eigenvals()=={1:2} and len((J-sp.eye(2)).nullspace())==1)
test('autovalor repetido diagonalizavel',len((2*sp.eye(2)-2*sp.eye(2)).nullspace())==2)
test('potencia de Jordan',all(J**t==sp.Matrix([[1,t],[0,1]]) for t in range(10)))
test('amplificacao transitoria',M.eigenvals()=={r(1,2):2} and (M*sp.Matrix([0,1])).norm()>1)
test('formula transitoria',all(M**t*sp.Matrix([0,1])==sp.Matrix([4*t*r(1,2)**(t-1),r(1,2)**t]) for t in range(1,10)))
p=r(4); seq=[]
for _ in range(3): p=12-r(3,5)*p; seq.append(p)
test('precos',seq==[r(48,5),r(156,25),r(1032,125)])
test('ponto fixo',12-r(3,5)*r(15,2)==r(15,2))
P=sp.Matrix([[r(4,5),r(3,10)],[r(1,5),r(7,10)]]); pi=sp.Matrix([r(3,5),r(2,5)])
test('Markov estocastica',sp.ones(1,2)*P==sp.ones(1,2) and min(P)>=0)
test('estacionariedade',P*pi==pi and sum(pi)==1)
test('trajetoria Markov',all(P**t*sp.Matrix([1,0])==pi+r(2,5)*r(1,2)**t*sp.Matrix([1,-1]) for t in range(12)))
Q=sp.Matrix([[0,1],[1,0]])
test('Markov periodica',Q.eigenvals()=={-1:1,1:1} and Q**2==sp.eye(2) and Q*sp.ones(2,1)/2==sp.ones(2,1)/2)
C=sp.Matrix([[r(1,5),r(1,10)],[r(1,10),r(1,4)]]); I=sp.eye(2); d=sp.Matrix([10,5]); inv=(I-C).inv(); w=inv*sp.ones(2,1); W=sp.diag(*w); S=W.inv()*C*W
xstar=inv*d
test('espectro Leontief',set(C.eigenvals())=={(9+sp.sqrt(17))/40,(9-sp.sqrt(17))/40})
test('solucao Leontief',xstar==sp.Matrix([r(800,59),r(500,59)]))
test('reciproca por similaridade',min(inv)>=0 and min(w)>=1 and all(sum(S[i,j] for j in range(2))==1-1/w[i]<1 for i in range(2)))
test('limite erro dez iteracoes',r(35,100)**10*r(800,59)<r(4,10000))
x=sp.zeros(2,1)
for _ in range(10): x=C*x+d
test('erro efetivo',max(abs(v) for v in x-xstar)<=r(35,100)**10*r(800,59))
Sigma=sp.Matrix([[4,2],[2,4]])
test('variancia PCA',Sigma.eigenvals()=={6:1,2:1} and r(6,8)==r(3,4))
print(f'{checks}/{checks} verificacoes adicionais aprovadas.')
