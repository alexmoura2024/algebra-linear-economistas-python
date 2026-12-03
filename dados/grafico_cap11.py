"""Atlas vetorial original para Capítulo 11.
Executar da raiz do projeto: python dados/grafico_cap11.py
O script NÃO utiliza dados empíricos: todos os parâmetros são didáticos.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figuras'/'cap11_espectro'
OUT.mkdir(parents=True,exist_ok=True)
BLUE='#126C94'; ORANGE='#E68A36'; INK='#142C42'; TEAL='#24857C'; GREY='#8596A4'; GRID='#DCE6EB'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.labelcolor':INK,'axes.edgecolor':GREY,'text.color':INK,'axes.titlesize':10,'axes.titleweight':'semibold','pdf.fonttype':42,'savefig.bbox':'tight'})

def fix(ax, equal=False):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(True,color=GRID,lw=.7)
    ax.set_axisbelow(True)
    if equal:ax.set_aspect('equal',adjustable='box')

def save(fig,name):
    fig.savefig(OUT/name,format='pdf',facecolor='white',bbox_inches='tight',pad_inches=.14)
    plt.close(fig)

# 1) Dominant and secondary eigendirections; before/after action on vectors.
A=np.array([[1.,.2],[.1,.9]])
fig,axs=plt.subplots(1,2,figsize=(9.2,3.6),sharex=True,sharey=True)
for a in axs:
    a.axhline(0,c=GREY,lw=.8);a.axvline(0,c=GREY,lw=.8);a.set_xlim(-2.5,3.5);a.set_ylim(-2.3,2.3);fix(a,equal=True)
vecs=[np.array([2.,1.]),np.array([1.,-1.]),np.array([1.4,.45])]
for v,c,nm in zip(vecs,[BLUE,ORANGE,TEAL],[r'$v_1$',r'$v_2$',r'$w$']):
    vv=v/np.linalg.norm(v)*1.8
    axs[0].arrow(0,0,*vv,color=c,head_width=.10,length_includes_head=True,lw=2)
    axs[1].arrow(0,0,*(A@vv),color=c,head_width=.10,length_includes_head=True,lw=2)
for i,a in enumerate(axs):
    a.set_title(['Vetores no domínio','Imagens sob A'][i]);a.set_xlabel('Componente 1');a.set_ylabel('Componente 2')
axs[0].text(-2.15,-1.9,'Azul: autovetor de 1,1\nLaranja: autovetor de 0,8',fontsize=8)
axs[1].text(-2.15,-1.9,'As direções azul e laranja\nsão invariantes',fontsize=8)
fig.tight_layout(w_pad=2);save(fig,'autodirecoes.pdf')

# 2) trajectories of economic growth model
xx=np.array([np.linalg.matrix_power(A,t)@np.array([3.,0.]) for t in range(18)])
fig,axs=plt.subplots(1,2,figsize=(9.2,3.45));t=np.arange(len(xx))
axs[0].plot(t,xx[:,0],'-o',ms=3,color=BLUE,label='Atividade 1');axs[0].plot(t,xx[:,1],'-s',ms=3,color=ORANGE,label='Atividade 2')
axs[0].set(xlabel='Período t',ylabel='Nível de atividade (índice)',title='Evolução dos níveis');axs[0].legend(frameon=False,fontsize=8);fix(axs[0])
axs[1].plot(xx[:,0],xx[:,1],'-o',color=TEAL,ms=3)
axs[1].scatter([xx[0,0]],[xx[0,1]],s=70,marker='x',color=ORANGE,label='Início')
axs[1].set(xlabel='Atividade 1 (índice)',ylabel='Atividade 2 (índice)',title='Trajetória no plano de estados');axs[1].legend(frameon=False,fontsize=8);fix(axs[1])
fig.tight_layout(w_pad=2);save(fig,'trajetoria_crescimento.pdf')

# 3) scalar eigenmode stability regimes
fig,ax=plt.subplots(figsize=(8.6,3.5));t=np.arange(0,21)
for l,c,label in [(.7,BLUE,'0,7: amortecimento'),(-.7,ORANGE,'−0,7: oscilação amortecida'),(1.05,TEAL,'1,05: expansão')]:
    ax.plot(t,l**t,'-o',markersize=2.2,lw=1.65,color=c,label=label)
ax.axhline(0,color=GREY,lw=.8);ax.set(xlabel='Período t',ylabel=r'Amplitude $z_t=\lambda^t$',title='Comportamento de modos segundo o autovalor');ax.legend(frameon=False,ncol=2,fontsize=8);fix(ax);fig.tight_layout();save(fig,'regimes_estabilidade.pdf')

# 4) Cobweb map and price convergence (hypothetical model)
fig,axs=plt.subplots(1,2,figsize=(9.1,3.45));p=np.empty(14);p[0]=4.
for i in range(13):p[i+1]=12-.6*p[i]
axs[0].plot(np.arange(14),p,'-o',color=BLUE,ms=3);axs[0].axhline(7.5,color=ORANGE,ls='--',label='Equilíbrio: 7,5');axs[0].set(xlabel='Período t',ylabel='Preço (u.m./unidade)',title='Convergência com alternância');axs[0].legend(frameon=False,fontsize=8);fix(axs[0])
x=np.linspace(2,12,120);axs[1].plot(x,12-.6*x,color=BLUE,label=r'$p_{t+1}=12-0,6p_t$');axs[1].plot(x,x,'--',color=GREY,label=r'$p_{t+1}=p_t$')
for i in range(6):axs[1].plot([p[i],p[i]],[p[i],p[i+1]],color=ORANGE,lw=1.1);axs[1].plot([p[i],p[i+1]],[p[i+1],p[i+1]],color=ORANGE,lw=1.1)
axs[1].scatter([7.5],[7.5],color=TEAL,s=40,zorder=4);axs[1].set(xlabel=r'$p_t$',ylabel=r'$p_{t+1}$',title='Diagrama de iteração');axs[1].legend(frameon=False,fontsize=7);fix(axs[1]);fig.tight_layout(w_pad=2);save(fig,'ajuste_precos.pdf')

# 5) Markov chain stationary composition
P=np.array([[.8,.3],[.2,.7]]);prob=np.array([1.,0.]);states=[prob.copy()]
for _ in range(10):prob=P@prob;states.append(prob.copy())
states=np.array(states);fig,axs=plt.subplots(1,2,figsize=(9.1,3.4));t=np.arange(len(states))
axs[0].plot(t,states[:,0],'-o',ms=3,color=BLUE,label='Grupo 1');axs[0].plot(t,states[:,1],'-s',ms=3,color=ORANGE,label='Grupo 2');axs[0].axhline(.6,color=BLUE,ls=':',lw=1);axs[0].axhline(.4,color=ORANGE,ls=':',lw=1)
axs[0].set(xlabel='Período t',ylabel='Participação (fração)',title='Composição ao longo do tempo');axs[0].legend(frameon=False,fontsize=8);fix(axs[0]);axs[0].set_ylim(0,1)
axs[1].plot([0,1],[1,0],color=GRID,lw=6,solid_capstyle='round');axs[1].plot(states[:,0],states[:,1],'-o',color=TEAL,ms=4)
axs[1].scatter([.6],[.4],s=85,color=ORANGE,marker='*',zorder=5,label='Estado estacionário')
axs[1].set(xlabel='Participação do grupo 1',ylabel='Participação do grupo 2',title='Simplex de dois grupos');axs[1].set(xlim=(-.05,1.05),ylim=(-.05,1.05));axs[1].legend(frameon=False,fontsize=8);fix(axs[1]);fig.tight_layout(w_pad=2);save(fig,'markov_convergencia.pdf')

# 6) Leontief fixed-point iteration
C=np.array([[.2,.1],[.1,.25]]);d=np.array([10.,5.]);z=np.zeros(2);Z=[z.copy()]
for _ in range(13):z=C@z+d;Z.append(z.copy())
Z=np.array(Z);s=np.linalg.solve(np.eye(2)-C,d);res=np.linalg.norm(Z-s,axis=1)
fig,axs=plt.subplots(1,2,figsize=(9.1,3.45));axs[0].plot(Z[:,0],Z[:,1],'-o',ms=3,color=BLUE);axs[0].scatter([s[0]],[s[1]],color=ORANGE,marker='*',s=100,label='Solução fixa');axs[0].set(xlabel='Produção setor 1',ylabel='Produção setor 2',title='Iteração a partir de produção zero');axs[0].legend(frameon=False,fontsize=8);fix(axs[0]);axs[1].semilogy(range(len(res)),res,'-o',color=TEAL,ms=3);axs[1].set(xlabel='Iteração k',ylabel='Norma do erro',title='Convergência geométrica');fix(axs[1]);fig.tight_layout(w_pad=2);save(fig,'leontief_iterativo.pdf')

# 7) PCA geometric ellipse principal axes; covariance 4,2;2,4
fig,ax=plt.subplots(figsize=(6.8,4.5));Sigma=np.array([[4.,2.],[2.,4.]])
vals,vecs=np.linalg.eigh(Sigma);theta=np.linspace(0,2*np.pi,400);circ=np.vstack([np.cos(theta),np.sin(theta)]);xy=vecs@np.diag(np.sqrt(vals))@circ
ax.plot(xy[0],xy[1],color=BLUE,lw=2,label=r'Elipse $z^T\Sigma^{-1}z=1$')
for i,c,label in [(1,ORANGE,'Maior variância'),(0,TEAL,'Menor variância')]:
    v=vecs[:,i]*np.sqrt(vals[i]);ax.plot([-v[0],v[0]],[-v[1],v[1]],color=c,lw=2.3,label=label)
ax.set(xlabel='Indicador padronizado 1',ylabel='Indicador padronizado 2',title='Eixos principais de uma matriz de covariância hipotética');ax.legend(frameon=False,fontsize=8,loc='upper left');fix(ax,equal=True);fig.tight_layout();save(fig,'covariancia_eixos.pdf')

# 8) Jordan counterexample
J=np.array([[1.,1.],[0.,1.]]);v=np.array([0.,1.]);traj=np.array([np.linalg.matrix_power(J,t)@v for t in range(12)])
fig,axs=plt.subplots(1,2,figsize=(9.1,3.4));axs[0].plot(range(12),traj[:,0],'-o',color=ORANGE,ms=3,label=r'$x_{1,t}=t$');axs[0].plot(range(12),traj[:,1],'-s',color=BLUE,ms=3,label=r'$x_{2,t}=1$');axs[0].set(xlabel='Período t',ylabel='Estado',title='Autovalor 1 não implica estabilidade');axs[0].legend(frameon=False);fix(axs[0])
axs[1].plot(traj[:,0],traj[:,1],'-o',ms=3,color=TEAL);axs[1].set(xlabel=r'$x_{1,t}$',ylabel=r'$x_{2,t}$',title='Crescimento por bloco de Jordan');axs[1].set_ylim(0,1.7);fix(axs[1]);fig.tight_layout(w_pad=2);save(fig,'jordan_crescimento.pdf')
print('8 figuras exportadas:',*(p.name for p in OUT.glob('*.pdf')))
