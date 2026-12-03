"""Atlas gráfico para o Capítulo 13. Executar na raiz: python dados/grafico_cap13.py
Figuras PDF vetoriais originais, parâmetros importados do CSV da Tabela 14 IBGE.
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analise_leontief_v14 import resultados

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'figuras/cap13_leontief'
OUT.mkdir(parents=True, exist_ok=True)
B='#126C94'; O='#E68A36'; K='#142C42'; G='#60717B'; BG='#F1F5F8'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5,'axes.titlesize':11,
                     'axes.labelcolor':K,'text.color':K,'axes.edgecolor':'#B9C8D0',
                     'xtick.color':G,'ytick.color':G,'figure.facecolor':'white',
                     'axes.spines.top':False,'axes.spines.right':False,
                     'savefig.facecolor':'white'})

def save(fig,name):
    fig.savefig(OUT/name, bbox_inches='tight')
    plt.close(fig)

def network(A):
    # Self loops recorded in legend to avoid overlapping arrows.
    fig, ax=plt.subplots(figsize=(9.4,4.8));ax.set_xlim(0,10);ax.set_ylim(0,5);ax.axis('off')
    pos=[(1.8,3.9),(8.2,3.9),(5.0,0.9)]
    names=['Agropecuária','Indústrias\nextrativas','Indústrias de\ntransformação']
    for (x,y),name in zip(pos,names):
        ax.add_patch(FancyBboxPatch((x-1.0,y-.32),2.0,.67,boxstyle='round,pad=0.06,rounding_size=.12',
                                 facecolor='#EAF5F9',edgecolor=B,lw=1.4))
        ax.text(x,y,name,ha='center',va='center',fontsize=9,weight='bold')
    # Source i to target j weight Aij. Bidirectional paths offset to be readable.
    pairs=[(0,1),(1,0),(0,2),(2,0),(1,2),(2,1)]
    for i,j in pairs:
        x,y=pos[i];u,v=pos[j];delta=np.array([u-x,v-y]); direction=delta/np.linalg.norm(delta)
        start=np.array([x,y])+direction*1.05;end=np.array([u,v])-direction*1.05
        rad=.24
        ax.add_patch(FancyArrowPatch(start,end,connectionstyle=f'arc3,rad={rad}',arrowstyle='-|>',
                          lw=1.3,mutation_scale=11,color=B if i<j else O,alpha=.92))
        mid=(start+end)/2
        offset=np.array([-direction[1],direction[0]])*(-.36)
        if abs(x-u)<0.01: offset=np.array([.25,0])
        ax.text(*(mid+offset),f'{A[i,j]:.4f}',ha='center',va='center',fontsize=8,
                bbox={'facecolor':'white','edgecolor':'none','alpha':.94,'pad':1.2})
    ax.text(5,4.85,'Requisitos diretos entre três atividades (Brasil, 2015)',ha='center',weight='bold',fontsize=12)
    ax.text(5,.12,'Autoconsumo na diagonal: agro 0,040534 · extrativas 0,054401 · transformação 0,273069',
             ha='center',color=G,fontsize=8.3)
    ax.text(5,4.52,'Setas do setor fornecedor ao setor consumidor; caminhos por outros setores excluídos',ha='center',color=G,fontsize=8)
    save(fig,'rede_insumos_3setores.pdf')

def heatmap(A):
    fig,ax=plt.subplots(figsize=(7.3,4.9));cm=LinearSegmentedColormap.from_list('econ',['#eff7fa','#bdd9e6',B])
    im=ax.imshow(A,cmap=cm,vmin=0,vmax=max(A.ravel()),aspect='equal')
    names=['Agro','Extrativas','Transformação']
    ax.set_xticks(range(3),names);ax.set_yticks(range(3),names)
    ax.set_xlabel('Atividade utilizadora (coluna)');ax.set_ylabel('Atividade fornecedora (linha)')
    ax.set_title('Coeficientes técnicos: recorte da Tabela 14, IBGE 2015',weight='bold',pad=14)
    for i in range(3):
        for j in range(3):
            ax.text(j,i,f'{A[i,j]:.6f}',ha='center',va='center',color='white' if A[i,j]>.16 else K,
                    weight='bold',fontsize=10)
    ax.tick_params(length=0);fig.colorbar(im,ax=ax,shrink=.75,pad=.05,label='Coeficiente direto')
    save(fig,'mapa_calor_2015.pdf')

def output_bars(d,x):
    fig,ax=plt.subplots(figsize=(8.1,4.7));ii=np.arange(3);w=.34
    ax.bar(ii-w/2,d,width=w,label='Demanda final hipotética',color=B)
    ax.bar(ii+w/2,x,width=w,label='Produção bruta requerida',color=O)
    ax.set_xticks(ii,['Agropecuária','Extrativas','Transformação'])
    ax.set_ylim(0,235);ax.set_ylabel('Unidades monetárias didáticas')
    ax.set_title('Produção requerida para satisfazer a demanda final no recorte',weight='bold',pad=13)
    for bars in ax.containers:
        for b in bars:ax.text(b.get_x()+b.get_width()/2,b.get_height()+3,f'{b.get_height():.1f}',
                              ha='center',fontsize=8.5)
    ax.legend(loc='upper left',frameon=False);ax.grid(axis='y',alpha=.14);save(fig,'demanda_producao.pdf')

def multiplier(L):
    vals=L.sum(axis=0);fig,ax=plt.subplots(figsize=(7.8,4.8));bars=ax.bar(range(3),vals,color=[B,'#3B8CAC',O],width=.58)
    ax.set_xticks(range(3),['Agropecuária','Extrativas','Transformação']);ax.set_ylim(0,1.84)
    ax.set_ylabel('Produção bruta / 1 unidade de demanda')
    ax.set_title('Multiplicadores internos ao recorte de três atividades',weight='bold',pad=12)
    ax.axhline(1,color=G,ls='--',lw=1);ax.grid(axis='y',alpha=.14)
    for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+.04,f'{v:.4f}',ha='center',weight='bold')
    ax.text(.99,.98,'Não são multiplicadores nacionais completos',transform=ax.transAxes,ha='right',va='top',fontsize=8.4,color=G)
    save(fig,'multiplicadores_recorte.pdf')

def decomposition(r):
    init=r['shock'];direto=r['direto'];ind=r['indireto'];idx=np.arange(3)
    fig,ax=plt.subplots(figsize=(8.1,5));ax.bar(idx,init,color='#6F8490',label='Demanda final inicial')
    ax.bar(idx,direto,bottom=init,color=B,label='Requisitos diretos')
    ax.bar(idx,ind,bottom=init+direto,color=O,label='Requisitos indiretos')
    ax.set_xticks(idx,['Agropecuária','Extrativas','Transformação']);ax.set_ylabel('Variação em unidades hipotéticas')
    ax.set_title('Choque de demanda final: +10 em transformação',weight='bold',pad=13)
    for i,v in enumerate(r['total']):ax.text(i,v+.3,f'{v:.3f}',ha='center',weight='bold')
    ax.set_ylim(0,16.4);ax.legend(frameon=False,loc='upper left');ax.grid(axis='y',alpha=.13)
    save(fig,'decomposicao_efeitos.pdf')

def neumann(A,L):
    n=13;I=np.eye(3);S=np.zeros_like(A);errors=[]
    for k in range(n):
        S=S+np.linalg.matrix_power(A,k)
        errors.append(np.linalg.norm(L-S,ord=np.inf))
    fig,ax=plt.subplots(figsize=(8.0,4.5));ax.semilogy(range(n),errors,marker='o',ms=4,lw=2,color=B)
    ax.set_xlabel('Maior potência incluída k em I + A + ... + A^k')
    ax.set_ylabel('Erro de truncamento ||L - S_k||∞')
    ax.set_title('Convergência da série de Leontief (recorte IBGE 2015)',weight='bold',pad=13)
    ax.grid(alpha=.2,which='both');ax.set_xlim(-.15,n-.75)
    save(fig,'convergencia_neumann.pdf')

def main():
    r=resultados();network(r['A']);heatmap(r['A']);output_bars(r['d'],r['x']);multiplier(r['L']);
    decomposition(r);neumann(r['A'],r['L']);print('6 figuras PDF vetoriais geradas:',OUT)

if __name__ == '__main__': main()
