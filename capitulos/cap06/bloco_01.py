import numpy as np

p = np.array([12., 5., 3.])
q = np.array([2., 6., 4.])
dq = np.array([1., -2., 3.])
valor = p @ q
variacao = p @ dq
assert np.isclose(valor, 66.)
assert np.isclose(variacao, 11.)
assert np.all(q + dq >= 0)
print('Valor inicial:', valor)
print('Novo valor:', p @ (q + dq))

A = np.array([[2., 1.], [1., 3.], [0., 2.]])
s = np.array([10., 20.])
uso = A @ s
assert np.allclose(uso, [40., 70., 40.])
print('Uso de recursos:', uso)

alvo = np.array([40., 70., 42.])
s_ajuste, *_ = np.linalg.lstsq(A, alvo, rcond=None)
residuo = A @ s_ajuste - alvo
print('Norma do residuo:', np.linalg.norm(residuo))
assert np.linalg.norm(residuo) > 1e-8
print('Plano cabe nas capacidades:', np.all(uso <= alvo))
