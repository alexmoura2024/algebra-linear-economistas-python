"""Laboratório NumPy — matrizes artificiais; não usar como estimativas do IBGE."""
import numpy as np
P=np.array([[.80,.15,.20],[.15,.70,.25],[.05,.15,.55]])
p0=np.array([.5,.3,.2])
pi=np.array([39/86,16/43,15/86])
assert np.allclose(P.sum(axis=0),1)
for t in (0,1,2,5,10,20):
 x=np.linalg.matrix_power(P,t)@p0
 print(f't={t}: {x.round(6)}, erro L1={np.abs(x-pi).sum():.6g}')
assert np.allclose(P@pi,pi)
assert np.allclose(np.linalg.matrix_power(P,100)@p0,pi)
G=np.array([[.7,.12,.05],[.25,.73,.25],[.05,.15,.7]])
q=np.array([.4,.35,.25]);print('Categorias hipotéticas dos filhos:',G@q)
print('Autovalores:',np.linalg.eigvals(P))
print('Matrizes hipotéticas: nenhuma destas transições foi estimada da PNAD.')
