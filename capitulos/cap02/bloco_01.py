import numpy as np

A = np.array([
    [1., 1., 1.],
    [2., 1., 3.],
    [1., 2., 1.]
])
b = np.array([90., 170., 110.])

x = np.linalg.solve(A, b)
residuo = A @ x - b

print("Solucao:", x)
print("Residuo:", residuo)
print("Norma do residuo:", np.linalg.norm(residuo))
print("Posto:", np.linalg.matrix_rank(A))

# Experimente mudar apenas o primeiro valor de b
b_novo = np.array([100., 170., 110.])
x_novo = np.linalg.solve(A, b_novo)
print("Nova solucao:", x_novo)
print("Todos os niveis sao nao negativos?",
      np.all(x_novo >= 0))
