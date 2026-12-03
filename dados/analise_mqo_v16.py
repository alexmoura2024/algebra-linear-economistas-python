"""V16 — regressão histórica Longley e exemplo exato.

Base: Longley (1967), distribuída em statsmodels (domínio público).
Dados US 1947–1962. Este script faz estatística descritiva, NÃO identifica causalidade.
Execução: python dados/analise_mqo_v16.py (a partir da raiz do projeto).
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sympy import Matrix, Rational

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "longley_1947_1962.csv"


def regressao_longley():
    d = pd.read_csv(CSV)
    required = {"YEAR", "GNP", "TOTEMP", "UNEMP", "GNPDEFL", "ARMED", "POP"}
    assert required.issubset(d.columns), "CSV sem campos esperados"
    y = d.TOTEMP.to_numpy(dtype=float)
    X = np.column_stack([np.ones(len(d)), d.GNP.to_numpy()/1000,
                         d.UNEMP.to_numpy()/1000])
    beta, resid_array, rank, singular = np.linalg.lstsq(X, y, rcond=None)
    e = y-X@beta
    r2 = 1-(e@e)/np.sum((y-y.mean())**2)
    assert len(d)==16 and (d.YEAR.min(),d.YEAR.max())==(1947,1962)
    assert rank==3
    assert np.allclose(beta, [52382.1671, 37.840327, -543.574332], rtol=2e-6)
    assert abs(r2-0.9806546258011051)<1e-10
    orth = np.linalg.norm(X.T@e)/(np.linalg.norm(X,ord=2)*np.linalg.norm(e))
    assert orth < 1e-10,orth
    six=d[['GNPDEFL','GNP','UNEMP','ARMED','POP','YEAR']].to_numpy(float)
    X6=np.column_stack([np.ones(len(y)),six])
    Z=(six-six.mean(axis=0))/six.std(axis=0,ddof=0)
    X6scaled=np.column_stack([np.ones(len(y)),Z])
    cond_raw=np.linalg.cond(X6)
    cond_scaled=np.linalg.cond(X6scaled)
    assert np.linalg.matrix_rank(X6)==7
    assert cond_raw>1e8 and 50<cond_scaled<200
    print("Dados históricos: Longley, US 1947–1962; n=16")
    print("MQO [intercepto, GNP/1000, UNEMP/1000] =",beta)
    print("SSE =", e@e, "; R² =",r2)
    print("Ortogonalidade relativa =",orth)
    print("Condição completa: unidades originais = %.5g; padronizadas = %.5g"%(cond_raw,cond_scaled))
    return dict(data=d,X=X,y=y,beta=beta,e=e,R2=r2,X6=X6,X6scaled=X6scaled)


def regressao_didatica_exata():
    X=Matrix([[1,0],[1,1],[1,2],[1,3]])
    y=Matrix([1,2,2,4])
    beta=(X.T*X).inv()*X.T*y
    e=y-X*beta
    H=X*(X.T*X).inv()*X.T
    assert list(beta)==[Rational(9,10),Rational(9,10)]
    assert sum(e.applyfunc(lambda z:z*z))==Rational(7,10)
    assert list(X.T*e)==[0,0]
    assert list(H.diagonal())==[Rational(7,10),Rational(3,10),Rational(3,10),Rational(7,10)]
    return X,y,beta,e,H

if __name__ == '__main__':
    regressao_didatica_exata()
    regressao_longley()
    print('Verificação algébrica + observacional — OK')
