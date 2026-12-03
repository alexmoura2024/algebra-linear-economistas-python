# Matriz aumentada do sistema
M = [[1, 1, 1, 60],[2, 1, 3, 120],[1, 2, 1, 80]]

print("Matriz inicial:")
for linha in M: print(linha)

# Passo 1: L2 <- L2 - 2*L1
for j in range(4): M[1][j] = M[1][j] - 2*M[0][j]

print("\nApos L2 <- L2 - 2*L1:")
for linha in M: print(linha)

# Passo 2: L3 <- L3 - L1
for j in range(4): M[2][j] = M[2][j] - M[0][j]

print("\nApos L3 <- L3 - L1:")
for linha in M:print(linha)

# Passo 3: L3 <- L3 + L2
for j in range(4): M[2][j] = M[2][j] + M[1][j]

print("\nMatriz escalonada:")
for linha in M: print(linha)

# Substituicao regressiva
x3 = M[2][3] / M[2][2]
x2 = (M[1][3] - M[1][2]*x3) / M[1][1]
x1 = (M[0][3] - M[0][1]*x2 - M[0][2]*x3) / M[0][0]

print("\nSolucao encontrada:")
print("x1 =", x1)
print("x2 =", x2)
print("x3 =", x3)

# Conferindo as equacoes originais
print("\nVerificacao das restricoes:")
print(x1 + x2 + x3)
print(2*x1 + x2 + 3*x3)
print(x1 + 2*x2 + x3)
