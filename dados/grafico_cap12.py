"""Figuras vetoriais originais: Capítulo 12, Álgebra Linear para Economistas.
Dados hipotéticos, gerados de forma determinística. Uso: python dados/grafico_cap12.py
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figuras' / 'cap12_formas'
OUT.mkdir(parents=True, exist_ok=True)
NAVY='#142C42'; BLUE='#126C94'; ORANGE='#E68A36'; MID='#64788B'; LIGHT='#EAF5F9'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':11,'axes.labelsize':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
H=np.array([[4,2],[2,4]],dtype=float)
Q=(1/np.sqrt(2))*np.array([[1,1],[1,-1]],dtype=float)
D=np.diag([6.,2.])

def axes2(ax,lim=3):
    ax.axhline(0,color=MID,lw=.9);ax.axvline(0,color=MID,lw=.9)
    ax.set_xlim(-lim,lim);ax.set_ylim(-lim,lim);ax.set_aspect('equal');ax.grid(alpha=.12)
    ax.set_xlabel('$x_1$');ax.set_ylabel('$x_2$')

def arr(ax,v,c,label):
    ax.arrow(0,0,v[0],v[1],head_width=.12,length_includes_head=True,color=c,lw=2)
    ax.text(v[0]+.07,v[1]+.07,label,color=c,fontweight='bold')

def save(fig,name):
    fig.tight_layout(pad=1.7)
    fig.savefig(OUT/name,bbox_inches='tight')
    plt.close(fig)

def bases():
    fig,axs=plt.subplots(1,2,figsize=(10,4.4))
    axes2(axs[0],2.1);axs[0].set_title('Base canônica: $e_1,e_2$')
    arr(axs[0],[1,0],BLUE,'$e_1$');arr(axs[0],[0,1],ORANGE,'$e_2$')
    axes2(axs[1],2.1);axs[1].set_title('Autovetores ortonormais de $H$')
    arr(axs[1],Q[:,0]*1.7,BLUE,'$u_1$');arr(axs[1],Q[:,1]*1.7,ORANGE,'$u_2$')
    save(fig,'bases_ortogonais.pdf')

def contours():
    a=np.linspace(-2,2,401); X,Y=np.meshgrid(a,a)
    Z=4*X*X+4*X*Y+4*Y*Y
    U,V=np.meshgrid(a,a); Zp=6*U*U+2*V*V
    levels=[1,2,4,6,10,16]
    fig,axs=plt.subplots(1,2,figsize=(10,4.4))
    for ax,z,title,labels in [(axs[0],Z,'Coordenadas originais',('$x_1$','$x_2$')),(axs[1],Zp,'Coordenadas próprias',('$z_1$','$z_2$'))]:
        c=ax.contour(X,Y,z,levels=levels,colors=[BLUE,BLUE,BLUE,ORANGE,ORANGE,ORANGE],linewidths=1.3)
        ax.clabel(c,inline=True,fontsize=8);ax.set_title(title);ax.set_aspect('equal');ax.grid(alpha=.12);ax.set_xlabel(labels[0]);ax.set_ylabel(labels[1])
    save(fig,'curvas_nivel.pdf')

def definitude():
    x=np.linspace(-2.1,2.1,360);X,Y=np.meshgrid(x,x)
    vals=[(2*X**2+Y**2,'Definida positiva','bacia'),(2*X**2,'Semidefinida positiva','vale'),(2*X**2-Y**2,'Indefinida','sela')]
    fig,axs=plt.subplots(1,3,figsize=(12,4.05))
    for ax,(Z,title,_) in zip(axs,vals):
        levels=[1,2,3,5,7] if Z.min()>=0 else [-4,-2,-1,0,1,2,4]
        ax.contour(X,Y,Z,levels=levels,cmap='coolwarm' if Z.min()<0 else 'Blues',linewidths=1.3)
        ax.set_title(title);ax.set_xlabel('$x_1$');ax.set_ylabel('$x_2$');ax.set_aspect('equal');ax.grid(alpha=.10)
    save(fig,'definitude_comparada.pdf')

def rayleigh():
    t=np.linspace(0,2*np.pi,500)
    R=4+2*np.sin(2*t)
    fig,axs=plt.subplots(1,2,figsize=(10,4.1))
    axs[0].plot(t*180/np.pi,R,color=BLUE,lw=2.4);axs[0].axhline(2,color=ORANGE,ls='--');axs[0].axhline(6,color=ORANGE,ls='--');axs[0].set(xlabel='Ângulo da direção (graus)',ylabel=r'$R_H(\theta)$',title='Quociente de Rayleigh sobre o círculo')
    axs[0].set_xlim(0,360);axs[0].grid(alpha=.16)
    th=np.linspace(0,2*np.pi,500)
    axs[1].plot(np.cos(th),np.sin(th),color=MID,lw=1.4)
    u=Q[:,0];v=Q[:,1];axes2(axs[1],1.45);arr(axs[1],u,BLUE,r'$\lambda=6$');arr(axs[1],v,ORANGE,r'$\lambda=2$')
    axs[1].set_title('Direções próprias (círculo unitário)');save(fig,'rayleigh_direcoes.pdf')

def portfolio():
    w=np.linspace(-.4,1.4,600); risk=4*w*w+2*w*(1-w)+2*(1-w)**2
    fig,ax=plt.subplots(figsize=(9,4.6));ax.plot(w,risk,color=BLUE,lw=2.7,label=r'$w^T\Sigma w$')
    ax.axvline(.25,color=ORANGE,ls='--',lw=1.6);ax.scatter([.25,.5],[1.75,2],c=[ORANGE,NAVY],zorder=3)
    ax.annotate('Mínimo $(0,25;1,75)$',(.25,1.75),(.36,2.4),arrowprops=dict(arrowstyle='->',color=ORANGE),color=NAVY)
    ax.annotate('Pesos iguais $(0,50;2)$',(.5,2),(.65,3.25),arrowprops=dict(arrowstyle='->',color=NAVY),color=NAVY)
    ax.axvspan(0,1,color=LIGHT,alpha=.6,label='Sem venda a descoberto')
    ax.set(xlabel='Peso do primeiro ativo $w_1$',ylabel='Variância (unidades quadráticas)',title='Carteira hipotética: risco quadrático e mínimo');ax.grid(alpha=.13)
    save(fig,'carteira_risco.pdf')

def optimization():
    x=np.linspace(-.3,4.1,330);y=np.linspace(-1,3,300);X,Y=np.meshgrid(x,y)
    F=.5*(4*X*X+4*X*Y+4*Y*Y)-10*X-8*Y
    fig,ax=plt.subplots(figsize=(9,4.9));ct=ax.contour(X,Y,F,levels=[-13.8,-13,-12,-10,-7,-3,2,8],colors=BLUE,linewidths=1.35)
    ax.clabel(ct,fontsize=8);ax.scatter([2],[1],color=ORANGE,s=55,label='Ótimo $(2,1)$',zorder=3)
    ax.set(xlabel='$x_1$ (intensidade)',ylabel='$x_2$ (intensidade)',title=r'Função convexa: $f(x)=\frac{1}{2}x^T Hx-b^T x$');ax.set_aspect('equal');ax.legend();ax.grid(alpha=.13)
    save(fig,'otimizacao_quadratica.pdf')

def valley():
    x=np.linspace(-.5,3,350);y=np.linspace(-.5,3,350);X,Y=np.meshgrid(x,y)
    Z=.5*(X+Y)**2-2*(X+Y)
    fig,ax=plt.subplots(figsize=(9,4.9)); ct=ax.contour(X,Y,Z,levels=[-1.9,-1.6,-1.2,-.5,.5,2,5],colors=BLUE,linewidths=1.2)
    ax.clabel(ct,fontsize=8); t=np.linspace(0,2,100);ax.plot(t,2-t,color=ORANGE,lw=3,label='$x_1+x_2=2$ (mínimos viáveis)')
    ax.set(xlabel='$x_1$',ylabel='$x_2$',title='Hessiana semidefinida: vale de ótimos');ax.set_aspect('equal');ax.grid(alpha=.13);ax.legend(loc='upper right')
    save(fig,'semidefinida_vale.pdf')

def geometry_metric():
    # Covariance ellipse vs quadratic form levels explicitly distinguished
    fig,axs=plt.subplots(1,2,figsize=(10,4.3));a=np.linspace(-3,3,380);X,Y=np.meshgrid(a,a)
    z1=4*X*X+4*X*Y+4*Y*Y
    inv=np.linalg.inv(H)
    z2=inv[0,0]*X*X+2*inv[0,1]*X*Y+inv[1,1]*Y*Y
    for ax,z,levels,title in [(axs[0],z1,[1,3,6,12],r'$x^THx=\kappa$'),(axs[1],z2,[.25,.5,1,2],r'$x^TH^{-1}x=\kappa$')]:
        c=ax.contour(X,Y,z,levels=levels,colors=[BLUE,BLUE,ORANGE,ORANGE]);ax.clabel(c,fontsize=8)
        ax.set(xlabel='$x_1$',ylabel='$x_2$',title=title);ax.set_aspect('equal');ax.grid(alpha=.1)
    save(fig,'matriz_vs_inversa.pdf')

if __name__ == '__main__':
    for name,fun in [('base',bases),('contornos',contours),('definitude',definitude),('rayleigh',rayleigh),('portfolio',portfolio),('optimization',optimization),('valley',valley),('duality',geometry_metric)]:
        fun();print('OK',name)
    print('Geradas',len(list(OUT.glob('*.pdf'))),'figuras em',OUT)
