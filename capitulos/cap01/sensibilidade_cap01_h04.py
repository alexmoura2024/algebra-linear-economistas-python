# Variacoes dos interceptos a e c.
a, c = 100, 20
da, dc = 10, 5  # altere estes valores
# Derivadas parciais (coeficientes constantes)
dP_da, dP_dc = 1/5, -1/5
dQ_da, dQ_dc = 3/5, 2/5
# Efeito previsto pelas derivadas
DP = dP_da*da + dP_dc*dc
DQ = dQ_da*da + dQ_dc*dc
P0, Q0 = (a-c)/5, (3*a+2*c)/5
P1 = ((a+da)-(c+dc))/5
Q1 = (3*(a+da)+2*(c+dc))/5
print(f'Delta previsto: {DP:.2f}, {DQ:.2f}')
print(f'Delta calculado: {P1-P0:.2f}, {Q1-Q0:.2f}')
print(f'Novo equilibrio: {P1:.2f}, {Q1:.2f}')
