# Altere a e c para investigar outros mercados.
a, c = 110, 20
P0, Q0 = 16, 68  # referencia: a=100, c=20
P = (a - c) / 5
Q = (3*a + 2*c) / 5
print(f'P* = {P:.2f}; Q* = {Q:.2f}')
print(f'Delta P* = {P-P0:.2f}')
print(f'Delta Q* = {Q-Q0:.2f}')
if P < 0 or Q < 0:
    print('Equilibrio sem viabilidade economica.')
