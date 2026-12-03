#!/usr/bin/env python3
"""Capitulo 10: graficos vetoriais reproduciveis. Executar da raiz: python dados/grafico_cap10.py"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figuras' / 'cap10_transformacoes'
OUT.mkdir(parents=True, exist_ok=True)

BLUE = '#126C94'; INK = '#142C42'; ORANGE = '#E68A36'
LIGHT = '#DCEEF4'; GRAY = '#8E9EAB'; PURPLE = '#7F69A8'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titleweight':'bold',
                     'axes.titlesize':11,'axes.labelsize':9,'pdf.fonttype':42,'ps.fonttype':42,
                     'savefig.facecolor':'white'})

SQUARE = np.array([[0,0],[1,0],[1,1],[0,1]])
EYE = np.eye(2)

def style_axis(ax, radius=5, xlabel='$x_1$', ylabel='$x_2$'):
    ax.axhline(0,color=INK,lw=.9,zorder=2); ax.axvline(0,color=INK,lw=.9,zorder=2)
    ax.set(xlim=(-radius,radius),ylim=(-radius,radius),xlabel=xlabel,ylabel=ylabel)
    ax.set_aspect('equal', adjustable='box')
    ax.tick_params(length=3,labelsize=8,colors='#526471')
    for sp in ax.spines.values(): sp.set_visible(False)

def grid_lines(ax,A,bounds=2,n=9):
    points=np.linspace(-bounds,bounds,n)
    for c in points:
        for p in (np.array([[c,-bounds],[c,bounds]]),np.array([[-bounds,c],[bounds,c]])):
            q=(A@p.T).T
            ax.plot(q[:,0],q[:,1],lw=.7,color=BLUE,alpha=.36,zorder=1)

def add_square(ax,A,color=ORANGE):
    pts=(A@SQUARE.T).T
    ax.add_patch(Polygon(pts,closed=True,facecolor=color,alpha=.17,edgecolor='none',zorder=3))
    ax.plot(*np.vstack((pts,pts[0])).T,color=color,lw=2.1,zorder=5)

def arrows(ax,A,labels=True):
    for i,col in enumerate((BLUE,ORANGE)):
        v=A@EYE[:,i]
        ax.annotate('',xy=v,xytext=(0,0),arrowprops={'arrowstyle':'-|>','color':col,
            'lw':2.5,'mutation_scale':14},zorder=7)
        if labels and np.linalg.norm(v)>1e-8:
            ax.annotate((r'$T(e_%d)$'%(i+1)),xy=v,xytext=(4,8+i*7),textcoords='offset points',
                        color=col,fontweight='bold',fontsize=9)

def graphic_pair(A,filename,label,circle=False,curve=False):
    A=np.asarray(A,dtype=float)
    corners=np.array([[-2,-2],[2,-2],[2,2],[-2,2]])
    radius=np.ceil(max(3.6,np.abs((A@corners.T).T).max()+.6))
    fig,axs=plt.subplots(1,2,figsize=(10.8,5.05),layout='constrained')
    for ax,M,title in zip(axs,(EYE,A),('DOMÍNIO: malha e base','IMAGEM: ação de T')):
        grid_lines(ax,M); add_square(ax,M); arrows(ax,M,labels=(ax is axs[1]))
        if circle:
            t=np.linspace(0,2*np.pi,600)
            pts=M@np.vstack((np.cos(t),np.sin(t)))
            ax.plot(pts[0],pts[1],lw=2.1,color=PURPLE,zorder=6)
        if curve:
            # fixed positive cone represented by its rays
            for v in (M@np.array([2.,0.]),M@np.array([0.,2.])):
                ax.plot([0,v[0]],[0,v[1]],lw=1.7,color=PURPLE,ls='--',zorder=4)
        style_axis(ax,radius)
        ax.set_title(title,color=INK)
    fig.suptitle(label,fontsize=13,color=INK,fontweight='bold')
    fig.savefig(OUT/filename,bbox_inches='tight',pad_inches=.14)
    plt.close(fig)

def noncommutativity():
    B=np.array([[1,1],[0,1]],float)
    A=np.array([[2,0],[0,1]],float)
    # First B, then A versus first A, then B
    fig,axs=plt.subplots(1,3,figsize=(12,4.4),layout='constrained')
    for ax,M,title in zip(axs,[EYE,A@B,B@A],['Original','A(Bx): primeiro B, depois A','B(Ax): primeiro A, depois B']):
        grid_lines(ax,M,bounds=1.6,n=7); add_square(ax,M); arrows(ax,M,False)
        style_axis(ax,4)
        ax.set_title(title,color=INK,fontsize=10)
    fig.suptitle('A ordem dos operadores altera o resultado',color=INK,fontsize=13,fontweight='bold')
    fig.savefig(OUT/'composicao_AB_BA.pdf',bbox_inches='tight',pad_inches=.12)
    plt.close(fig)

def cone():
    A=np.array([[2,1],[1,3]],float)
    fig,ax=plt.subplots(1,2,figsize=(10.6,4.8),layout='constrained')
    x=np.array([[0,0],[2,0],[2,1],[0,1]])
    u=(A@x.T).T
    for a,coords,title,labx,laby in [(ax[0],x,'Níveis de atividade','$x_1$ (unid.)','$x_2$ (unid.)'),
                                    (ax[1],u,'Uso de recursos, u=Ax','$u_1$ (unid.)','$u_2$ (unid.)')]:
        a.add_patch(Polygon(coords,closed=True,facecolor=LIGHT,edgecolor=BLUE,lw=2))
        a.scatter(coords[:,0],coords[:,1],color=ORANGE,s=33,zorder=5)
        for i,pt in enumerate(coords): a.annotate(str(i),xy=pt,xytext=(5,4),textcoords='offset points',fontsize=9,color=INK)
        a.axhline(0,color=INK,lw=.8);a.axvline(0,color=INK,lw=.8)
        a.set(xlim=(-.4,max(coords[:,0])*1.2+.3),ylim=(-.4,max(coords[:,1])*1.2+.3),xlabel=labx,ylabel=laby)
        a.set_aspect('equal',adjustable='box');a.set_title(title,color=INK)
        for sp in a.spines.values():sp.set_visible(False)
    fig.suptitle('A imagem de um conjunto limitado de planos de produção',color=INK,fontsize=13,fontweight='bold')
    fig.savefig(OUT/'economia_atividades_recursos.pdf',bbox_inches='tight',pad_inches=.14)
    plt.close(fig)

def revenue():
    P=np.diag([3.,1.5]);q=np.array([[0,0],[2,0],[2,3],[0,3]])
    r=(P@q.T).T
    fig,axs=plt.subplots(1,2,figsize=(10.6,4.8),layout='constrained')
    for ax,v,title,xx,yy in [(axs[0],q,'Cestas de quantidades','$q_1$ (unid.)','$q_2$ (unid.)'),
                             (axs[1],r,'Receitas por produto','$r_1$ (R$)','$r_2$ (R$)')]:
        ax.add_patch(Polygon(v,closed=True,facecolor=LIGHT,edgecolor=BLUE,lw=2))
        ax.scatter(v[:,0],v[:,1],s=35,color=ORANGE,zorder=5)
        ax.set(xlim=(-.5,max(v[:,0])+.7),ylim=(-.5,max(v[:,1])+.7),xlabel=xx,ylabel=yy)
        ax.set_aspect('equal',adjustable='box');ax.set_title(title,color=INK)
        ax.axhline(0,color=INK,lw=.8);ax.axvline(0,color=INK,lw=.8)
        for sp in ax.spines.values():sp.set_visible(False)
    fig.suptitle('A matriz de preços muda a escala e as unidades das coordenadas',color=INK,fontsize=12.5,fontweight='bold')
    fig.savefig(OUT/'economia_quantidades_receitas.pdf',bbox_inches='tight',pad_inches=.12)
    plt.close(fig)

def centralization():
    H=np.eye(3)-np.ones((3,3))/3
    x=np.array([3,6,9.]);y=H@x
    fig,ax=plt.subplots(1,2,figsize=(10.4,4.2),layout='constrained')
    for a,v,title in zip(ax,[x,y],['Observações originais','Observações centradas']):
        a.bar([1,2,3],v,color=[BLUE,BLUE,ORANGE],alpha=.78,width=.55)
        a.axhline(0,color=INK,lw=1)
        a.set(xticks=[1,2,3],xlabel='Período',ylabel='Valor',ylim=(-7,11))
        a.set_title(title,color=INK)
        for xx,val in zip([1,2,3],v):
            a.annotate(f'{val:g}',xy=(xx,val),xytext=(0,5 if val>=0 else -14),textcoords='offset points',ha='center',fontsize=9)
    fig.suptitle('Centralização linear: retirar a média de cada observação',fontsize=13,color=INK,fontweight='bold')
    fig.savefig(OUT/'economia_centralizacao.pdf',bbox_inches='tight',pad_inches=.12)
    plt.close(fig)

def main():
    graphic_pair([[1,1],[0,1]],'malha_cisalhamento.pdf','Cisalhamento: determinante 1 (área preservada)')
    graphic_pair([[0,-1],[1,0]],'malha_rotacao.pdf','Rotação de 90°: norma e orientação preservadas')
    graphic_pair([[1,0],[0,-1]],'malha_reflexao.pdf','Reflexão: determinante -1 (orientação invertida)')
    graphic_pair([[2,0],[0,.5]],'malha_dilatacao.pdf','Dilatação e compressão: determinante 1',circle=True)
    graphic_pair([[1,1],[0,0]],'nucleo_e_imagem.pdf','Projeção oblíqua: posto 1 e núcleo não trivial')
    graphic_pair([[2,.7],[.2,1.3]],'circulo_para_elipse.pdf','Imagem do círculo unitário por um operador invertível',circle=True)
    graphic_pair([[2,1],[1,3]],'tecnologia_grade.pdf','Mapa tecnológico: intensidades e necessidades de recursos',curve=True)
    noncommutativity();cone();revenue();centralization()
    print(f'{len(list(OUT.glob("*.pdf")))} figuras PDF geradas em {OUT}')

if __name__=='__main__':main()
