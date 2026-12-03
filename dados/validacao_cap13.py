"""Testes matemáticos de capítulo 13 e checagem explícita de proveniência."""
import sys
from pathlib import Path
import numpy as np
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from analise_leontief_v14 import resultados,matriz_ibge
A=sp.Matrix([[sp.Rational(1,5),sp.Rational(1,10)],[sp.Rational(3,10),sp.Rational(1,5)]])
I=sp.eye(2);L=(I-A).inv();d=sp.Matrix([70,50]);assert L*d==sp.Matrix([100,100]);assert (I-A).det()==sp.Rational(61,100)
assert L==sp.Matrix([[sp.Rational(80,61),sp.Rational(10,61)],[sp.Rational(30,61),sp.Rational(80,61)]])
assert sp.simplify(L*sp.Matrix([10,0])-sp.Matrix([10,0])-A*sp.Matrix([10,0]))==sp.Matrix([sp.Rational(68,61),sp.Rational(117,61)])
assert (I-A.T).inv()*sp.Matrix([2,3])==sp.Matrix([sp.Rational(250,61),sp.Rational(260,61)])
U=sp.Matrix([[sp.Rational(3,5),sp.Rational(1,2)],[sp.Rational(3,5),sp.Rational(3,5)]])
assert (sp.eye(2)-U).det()==sp.Rational(-7,50)
assert (sp.eye(2)-U).inv()*sp.Matrix([10,10])==sp.Matrix([-sp.Rational(450,7),-sp.Rational(500,7)])
r=resultados();Aemp=matriz_ibge();assert abs(r['rho']-0.3418389402215429)<1e-10
assert np.allclose(Aemp.sum(axis=0),[.248060,.165821,.391596]);assert np.linalg.norm(r['L']@r['d']-r['x'])<1e-10
assert np.allclose(r['direto'],[.76449,.42078,2.73069]);assert np.allclose(r['indireto'],[.36519558,.21124884,1.4429825])
assert np.allclose(r['total'],[1.12968558,.63202884,14.1736725]);assert np.allclose(r['L'].sum(axis=0),[1.38651758,1.24518257,1.59353869])
print('Capítulo 13: exatos sintéticos + recorte empírico IBGE + coerência de choques: OK')
