"""Reprodução do estudo de Leontief: IBGE 2015, Tabela 14, subbloco 3x3.
Apenas os coeficientes A são empíricos. Demanda e choques são hipotéticos.
Executar na raiz do projeto: python dados/analise_leontief_v14.py
"""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / 'dados/ibge_2015_recorte_DBn_3x3.csv'


def matriz_ibge():
    with CSV.open(encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))
    assert rows[0] == ['atividade', 'Agropecuaria', 'Extrativas', 'Transformacao']
    assert [r[0] for r in rows[1:]] == rows[0][1:]
    A = np.array([[float(z) for z in row[1:]] for row in rows[1:]], dtype=float)
    assert A.shape == (3, 3)
    return A


def resultados():
    A = matriz_ibge()
    I = np.eye(3)
    rho = max(abs(np.linalg.eigvals(A)))
    assert np.all(A >= 0) and rho < 1
    L = np.linalg.solve(I-A, I)
    d = np.array([100., 80., 120.])
    x = np.linalg.solve(I-A, d)
    shock = np.array([0., 0., 10.])
    total = L @ shock
    direto = A @ shock
    indireto = total - shock - direto
    assert np.max(np.abs((I-A) @ x-d)) < 1e-10
    assert np.max(np.abs((I-A) @ L-I)) < 1e-10
    assert np.max(np.abs(direto+indireto+shock-total)) < 1e-10
    assert np.allclose(np.sum(A, axis=0), [0.248060,0.165821,0.391596])
    assert np.allclose(x,[121.32014904,94.26262783,213.90822958])
    assert np.allclose(L.sum(axis=0),[1.38651758,1.24518257,1.59353869])
    return dict(A=A,I=I,rho=rho,L=L,d=d,x=x,shock=shock,
                total=total,direto=direto,indireto=indireto)


def main():
    r = resultados()
    np.set_printoptions(precision=8, suppress=True)
    for key in ('A','rho','L','d','x','shock','direto','indireto','total'):
        print(f'{key}:\n{r[key]}')
    print('multiplicadores:', r['L'].sum(axis=0))
    print('cond(I-A):', np.linalg.cond(r['I']-r['A']))
    print('residual infinito:',np.linalg.norm((r['I']-r['A'])@r['x']-r['d'],ord=np.inf))
    print('VALIDAÇÃO IBGE RECORTE V14: OK')


if __name__ == '__main__':
    main()
