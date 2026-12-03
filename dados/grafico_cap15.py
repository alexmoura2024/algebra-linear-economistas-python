"""Gera as 8 figuras vetoriais do Capítulo 15 (Python 3.10+, NumPy, pandas, Matplotlib).
Usa dados históricos Longley locais, além de ilustrações sintéticas explicitamente rotuladas.
Rodar da raiz ou de qualquer diretório: python dados/grafico_cap15.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'figuras'/'cap15_mqo'
OUT.mkdir(parents=True,exist_ok=True)
BLUE='#126C94'; ORANGE='#E68A36'; INK='#142C42'; SOFT='#9BB6C7'; GRAY='#526471'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':11,
 'axes.titleweight':'bold','axes.labelsize':9,'axes.edgecolor':'#8998A2',
 'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white',
 'axes.labelcolor':INK,'text.color':INK,'savefig.facecolor':'white'})

def save(fig,name):
    fig.savefig(OUT/name,bbox_inches='tight',pad_inches=.13)
    plt.close(fig)
    print('Gerado',name)

def style(ax):
    ax.grid(True,alpha=.18,lw=.65)
    ax.set_axisbelow(True)

# 1. Orthogonal projection on 2D column plane
fig=plt.figure(figsize=(8.8,5.4));ax=fig.add_subplot(111,projection='3d')
xx,yy=np.meshgrid(np.linspace(-.1,1.8,2),np.linspace(-.1,1.8,2));zz=np.zeros_like(xx)
ax.plot_surface(xx,yy,zz,alpha=.18,color=BLUE,edgecolor=SOFT,linewidth=.5)
yhat=np.array([1.05,1.05,0.0]);yv=np.array([1.05,1.05,1.25]);z0=np.zeros(3)
ax.quiver(*z0,*yhat,color=BLUE,lw=3,arrow_length_ratio=.09)
ax.quiver(*z0,*yv,color=ORANGE,lw=2.5,arrow_length_ratio=.08)
ax.plot([yhat[0],yv[0]],[yhat[1],yv[1]],[0,yv[2]],color='#C65A3A',lw=2.5)
ax.scatter(*yhat,color=BLUE,s=35);ax.scatter(*yv,color=ORANGE,s=35)
ax.text(1.07,1.06,1.3,'y (observado)',fontsize=10)
ax.text(1.12,1.03,-.1,'y ajustado',fontsize=10)
ax.text(1.12,1.02,.63,'e',fontsize=13,color='#C65A3A')
ax.text(.30,.25,.02,'Col(X)',fontsize=11,color=BLUE)
ax.set_xlim(0,1.9);ax.set_ylim(0,1.9);ax.set_zlim(0,1.55);ax.set_xlabel('eixo 1');ax.set_ylabel('eixo 2');ax.set_zlabel('direção residual')
ax.view_init(elev=22,azim=-58);ax.set_title('Projeção ortogonal no espaço de regressoras',pad=16)
fig.tight_layout();save(fig,'projecao_geometrica.pdf')
# 2. synthetic points line
x=np.arange(4); y=np.array([1,2,2,4]);fit=.9+.9*x; e=y-fit
fig,ax=plt.subplots(figsize=(8.6,4.7));style(ax)
ax.scatter(x,y,c=BLUE,s=65,label='Observações sintéticas',zorder=5)
xx=np.linspace(-.2,3.3,80);ax.plot(xx,.9+.9*xx,color=ORANGE,lw=2.4,label='MQO: 0,9 + 0,9x')
for xi,yi,yh in zip(x,y,fit):ax.plot([xi,xi],[yi,yh],color='#C65A3A',lw=1.75,alpha=.9)
ax.set(xlabel='Indicador x (unidades artificiais)',ylabel='Resposta y (unidades artificiais)',title='Resíduos verticais e ajuste por mínimos quadrados')
ax.legend(frameon=False,loc='upper left');fig.tight_layout();save(fig,'ajuste_sintetico.pdf')
# 3 residual/leverage
lev=np.array([.7,.3,.3,.7]);fig,(ax,ax2)=plt.subplots(1,2,figsize=(9.8,4.3))
ax.axhline(0,color=GRAY,lw=1);ax.bar(x,e,color=[BLUE,BLUE,ORANGE,BLUE],width=.65);ax.set_xticks(x);ax.set(xlabel='Observação',ylabel='Resíduo',title='Resíduos do ajuste');style(ax)
ax2.bar(x,lev,color=[ORANGE,BLUE,BLUE,ORANGE],width=.65);ax2.set_ylim(0,.85);ax2.set_xticks(x);ax2.set(xlabel='Observação',ylabel='Alavancagem h_ii',title='Extremos têm mais alavancagem');style(ax2)
fig.tight_layout();save(fig,'residuos_alavancagem.pdf')
# 4 condition
EPS=np.logspace(-1,-5,60);condX=[];condNormal=[]
for eps in EPS:
    mat=np.array([[1,1],[1,1+eps],[1,1+2*eps]],float)
    condX.append(np.linalg.cond(mat));condNormal.append(np.linalg.cond(mat.T@mat))
fig,ax=plt.subplots(figsize=(8.6,4.8));style(ax)
ax.loglog(EPS,condX,color=BLUE,lw=2.2,label='cond(X)')
ax.loglog(EPS,condNormal,color=ORANGE,lw=2.2,label='cond(XᵀX) ≈ cond(X)²')
ax.invert_xaxis();ax.set(xlabel='Perturbação ε que diferencia as colunas',ylabel='Número de condição (escala log)',title='O mau condicionamento é amplificado pelas equações normais')
ax.legend(frameon=False);fig.tight_layout();save(fig,'condicionamento.pdf')
# 5-8 Longley observed
D=pd.read_csv(ROOT/'dados'/'longley_1947_1962.csv');Y=D.TOTEMP.to_numpy(float);G=D.GNP.to_numpy(float)/1000;U=D.UNEMP.to_numpy(float)/1000;yr=D.YEAR.to_numpy(int)
X=np.column_stack([np.ones(len(Y)),G,U]);b=np.linalg.lstsq(X,Y,rcond=None)[0];e=Y-X@b
fig,ax=plt.subplots(figsize=(8.6,4.8));style(ax)
sc=ax.scatter(G,Y,c=yr,cmap='cividis',edgecolors='white',linewidth=.4,s=55,zorder=4)
bs=np.linalg.lstsq(np.column_stack([np.ones(len(Y)),G]),Y,rcond=None)[0]
xs=np.linspace(G.min(),G.max(),120)
ax.plot(xs,bs[0]+bs[1]*xs,color=ORANGE,lw=2.2,label='Reta simples de referência')
ax.set(xlabel='GNP / 1000 (escala histórica)',ylabel='TOTEMP (escala histórica)',title='Longley: emprego e produto nacional, EUA 1947–1962')
fig.colorbar(sc,ax=ax,label='Ano');ax.legend(frameon=False);fig.tight_layout();save(fig,'longley_emprego.pdf')
fig,ax=plt.subplots(figsize=(8.6,4.6));style(ax)
ax.axhline(0,color=GRAY,lw=1)
ax.plot(yr,e,'o-',color=BLUE,lw=1.8,ms=5)
ax.set_xticks(yr[::2]);ax.set(xlabel='Ano',ylabel='Resíduo de TOTEMP (unidade original)',title='Longley: resíduos do modelo com GNP e UNEMP')
fig.tight_layout();save(fig,'longley_residuos.pdf')
six=D[['GNPDEFL','GNP','UNEMP','ARMED','POP','YEAR']].to_numpy(float)
Z=(six-six.mean(axis=0))/six.std(axis=0,ddof=0)
sg=np.linalg.svd(np.column_stack([np.ones(16),Z]),compute_uv=False)
fig,ax=plt.subplots(figsize=(8.6,4.6));style(ax)
ax.bar(np.arange(1,len(sg)+1),sg,color=[BLUE]*5+[ORANGE]*2,width=.65)
ax.set_yscale('log');ax.set_xticks(np.arange(1,len(sg)+1));ax.set(xlabel='Índice do valor singular',ylabel='Valor singular (escala log)',title='Longley: singularidade aproximada após padronização')
fig.tight_layout();save(fig,'longley_valores_singulares.pdf')
# ridge; y centered and x standardized, 2 regressors
Z2=np.column_stack([G,U]);Z2=(Z2-Z2.mean(axis=0))/Z2.std(axis=0,ddof=0)
Y0=Y-Y.mean();lam=np.logspace(-3,3,120)
B=np.array([np.linalg.solve(Z2.T@Z2+l*np.eye(2),Z2.T@Y0) for l in lam])
fig,ax=plt.subplots(figsize=(8.6,4.6));style(ax)
ax.semilogx(lam,B[:,0],color=BLUE,lw=2.3,label='GNP padronizado')
ax.semilogx(lam,B[:,1],color=ORANGE,lw=2.3,label='UNEMP padronizado')
ax.axhline(0,color=GRAY,lw=.8);ax.set(xlabel='Penalidade λ (escala log)',ylabel='Coeficiente na escala de y',title='Longley: contração dos coeficientes por regularização ridge')
ax.legend(frameon=False);fig.tight_layout();save(fig,'ridge_caminho.pdf')
print('Finalizadas 8 figuras vetoriais em',OUT)
