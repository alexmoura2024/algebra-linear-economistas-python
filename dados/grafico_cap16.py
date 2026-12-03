"""Figuras vetoriais originais para o Capítulo 16 (modelos didáticos hipotéticos).
Requisitos: numpy, matplotlib, scipy. Execute da raiz do livro:
  python dados/grafico_cap16.py
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch
from scipy.optimize import linprog

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'figuras/cap16_otimizacao'
OUT.mkdir(parents=True,exist_ok=True)
BLUE='#126C94'; ORANGE='#E68A36'; INK='#142C42'; LIGHT='#EAF5F9'; GREEN='#4D8A68'; GRAY='#657783'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelcolor':INK,
 'axes.edgecolor':'#ACBEC7','xtick.color':INK,'ytick.color':INK,'pdf.fonttype':42,
 'axes.titlesize':11,'axes.titleweight':'semibold','axes.spines.top':False,
 'axes.spines.right':False,'figure.facecolor':'white','savefig.facecolor':'white'})

def save(fig,name):
 fig.savefig(OUT/name,format='pdf',bbox_inches='tight',pad_inches=.18)
 plt.close(fig)
 print('gerado:',name)

def style(ax,xlim=None,ylim=None,xlabel='$x_1$',ylabel='$x_2$',equal=False):
 if xlim:ax.set_xlim(*xlim)
 if ylim:ax.set_ylim(*ylim)
 ax.set_xlabel(xlabel);ax.set_ylabel(ylabel)
 ax.grid(alpha=.16,lw=.65)
 if equal:ax.set_aspect('equal',adjustable='box')

# 1. LP feasible region and isoprofit
fig,ax=plt.subplots(figsize=(6.9,4.7));xx=np.linspace(0,5,250)
ax.plot(xx,(8-xx)/2,color=BLUE,lw=2,label='$x_1+2x_2=8$')
ax.plot(xx,9-3*xx,color=GREEN,lw=2,label='$3x_1+x_2=9$')
poly=np.array([[0,0],[3,0],[2,3],[0,4]])
ax.add_patch(Polygon(poly,closed=True,color=BLUE,alpha=.12,zorder=0))
for pt,label,offset in [(poly[0],'$(0,0)$',(0.05,.18)),(poly[1],'$(3,0)$',(.05,.17)),(poly[2],'$(2,3)$',(.1,.18)),(poly[3],'$(0,4)$',(.12,.15))]:
 ax.scatter(*pt,s=32,color=INK,zorder=5);ax.annotate(label,pt,xytext=offset,textcoords='offset points',fontsize=9)
for z,ls in [(13,'--'),(22,'-')]:ax.plot(xx,(z-5*xx)/4,ls=ls,color=ORANGE,lw=2 if z==22 else 1.2,alpha=.9)
ax.annotate('ótimo: $z=22$',(2,3),xytext=(3.05,3.95),arrowprops=dict(arrowstyle='->',color=ORANGE),color=ORANGE)
style(ax,(0,4.5),(0,5.1));ax.legend(loc='upper right',frameon=False,fontsize=9)
ax.set_title('Região viável e curvas de lucro ($5x_1+4x_2$)')
save(fig,'lp_regiao_viavel.pdf')

# 2. Sensitivity to first resource capacity
fig,ax=plt.subplots(figsize=(6.9,4.3));bs=np.linspace(2,22,160)
values=[];lambdas=[]
for b in bs:
 r=linprog([-5,-4],A_ub=[[1,2],[3,1]],b_ub=[float(b),9.0],bounds=(0,None),method='highs')
 assert r.success
 values.append(-r.fun);lambdas.append(-r.ineqlin.marginals[0])
ax.plot(bs,values,color=BLUE,lw=2.5,label='$v(b_1)$: lucro máximo')
ax.scatter([8],[22],color=ORANGE,zorder=6)
ax.annotate('$b_1=8$, $v=22$',(8,22),xytext=(9.6,12.2),arrowprops=dict(arrowstyle='->',color=ORANGE),color=ORANGE)
ax.axvspan(6,12,alpha=.055,color=GREEN,label='base ativa nas proximidades de $b_1=8$')
style(ax,(2,22),(6,37),xlabel='Capacidade $b_1$',ylabel='Lucro ótimo $v(b_1)$')
ax.set_title('Sensibilidade: valor ótimo varia por regimes ativos');ax.legend(frameon=False,loc='lower right',fontsize=8.5)
save(fig,'preco_sombra_sensibilidade.pdf')

# 3. Dual feasible region and isocost for 8l1+9l2
fig,ax=plt.subplots(figsize=(6.7,4.6));L1=np.linspace(0,5.8,300);L2=np.linspace(0,6.1,300)
L1g,L2g=np.meshgrid(L1,L2)
ok=(L1g+3*L2g>=5)&(2*L1g+L2g>=4)
ax.contourf(L1g,L2g,ok.astype(float),levels=[.5,1.5],colors=[LIGHT],alpha=.95)
ax.plot(L1,(5-L1)/3,color=BLUE,lw=2,label=r'$\lambda_1+3\lambda_2=5$')
ax.plot(L1,4-2*L1,color=GREEN,lw=2,label=r'$2\lambda_1+\lambda_2=4$')
ax.plot(L1,(22-8*L1)/9,color=ORANGE,lw=2,label=r'$8\lambda_1+9\lambda_2=22$')
ax.scatter([1.4],[1.2],s=40,color=INK,zorder=5)
ax.annotate('$(7/5,6/5)$',xy=(1.4,1.2),xytext=(2.6,2.3),arrowprops=dict(arrowstyle='->',color=INK))
style(ax,(0,5.2),(0,5.0),xlabel=r'$\lambda_1$',ylabel=r'$\lambda_2$')
ax.set_title('Problema dual: restrições e preço mínimo dos recursos');ax.legend(frameon=False,loc='upper right',fontsize=8.7)
save(fig,'dual_precos_sombra.pdf')

# 4. Quad contour + triangular feasible region
fig,ax=plt.subplots(figsize=(6.9,4.8));x=np.linspace(0,3,260);y=np.linspace(0,2.65,250);X,Y=np.meshgrid(x,y)
Z=(X-2)**2+2*(Y-1)**2
c=ax.contour(X,Y,Z,levels=[.25,.5,2/3,1,2,3,5,7],colors=BLUE,alpha=.62)
ax.clabel(c,fontsize=8,fmt='%g')
ax.fill([0,2,0],[0,0,2],color=BLUE,alpha=.13)
ax.plot([0,2,0,0],[0,0,2,0],color=INK,lw=1.7)
ax.scatter([2],[1],color=GRAY,marker='x',s=55,zorder=5)
ax.annotate('mínimo livre $(2,1)$',(2,1),xytext=(2.14,1.65),fontsize=9,arrowprops=dict(arrowstyle='->',color=GRAY))
ax.scatter([4/3],[2/3],color=ORANGE,s=48,zorder=6)
ax.annotate('ótimo viável $(4/3,2/3)$',(4/3,2/3),xytext=(.6,2.25),fontsize=9,color=INK,arrowprops=dict(arrowstyle='->',color=ORANGE))
style(ax,(0,3),(0,2.65));ax.set_title('Otimização quadrática sob restrição de capacidade')
save(fig,'quadratica_curvas_nivel.pdf')

# 5. KKT complementary slackness geometry
fig,ax=plt.subplots(figsize=(6.5,4.5));xx=np.linspace(0,2.5,100)
ax.plot(xx,2-xx,color=INK,lw=2,label='$x_1+x_2=2$')
ax.fill([0,2,0],[0,0,2],color=LIGHT,alpha=.95)
pt=np.array([4/3,2/3]);ax.scatter([pt[0]],[pt[1]],color=ORANGE,s=45,zorder=5)
grad=np.array([2*(pt[0]-2),4*(pt[1]-1)]) # -4/3,-4/3
vec=np.array([.6,.6])
ax.arrow(pt[0],pt[1],vec[0],vec[1],head_width=.075,width=.017,color=GREEN,length_includes_head=True)
ax.text(pt[0]+.58,pt[1]+.62,r'$\nabla g=(1,1)$',color=GREEN,fontsize=9)
ax.arrow(pt[0],pt[1],-.52,-.52,head_width=.075,width=.017,color=ORANGE,length_includes_head=True)
ax.text(.17,.2,r'$\nabla f=(-4/3,-4/3)$',color=ORANGE,fontsize=9)
ax.text(pt[0]+.08,pt[1]-.2,'$x^*$',color=INK)
style(ax,(0,2.8),(0,2.5));ax.set_title('Condições KKT: equilíbrio entre gradiente e normal')
save(fig,'kkt_gradientes.pdf')

# 6. Minimum variance portfolio
fig,ax=plt.subplots(figsize=(6.8,4.4));w=np.linspace(0,1,250)
var=4*w*w+2*w*(1-w)+2*(1-w)**2
ax.plot(w,var,color=BLUE,lw=2.5)
ax.scatter([.25],[1.75],color=ORANGE,s=50,zorder=5)
ax.axvline(.25,ls='--',color=ORANGE,alpha=.7)
ax.annotate('variância mínima $7/4$',(.25,1.75),xytext=(.42,2.55),arrowprops=dict(arrowstyle='->',color=ORANGE))
style(ax,(0,1),(1.62,4.15),xlabel='Peso $w_1$ (ativo 1)',ylabel=r'Variância $w^T\Sigma w$');ax.set_title('Risco da carteira sintética: $w_2=1-w_1$')
save(fig,'carteira_variancia.pdf')

# 7. Matrix perturbation and conditioning
fig,ax=plt.subplots(figsize=(7,4.3));eps=np.logspace(-1,-5,100);delta=1e-5
relative=[];conds=[]
for e in eps:
 A=np.array([[1,1],[1,1+e]],dtype=float);xx=np.ones(2);b=A@xx
 xpert=np.linalg.solve(A,b+np.array([0,delta]))
 relative.append(np.linalg.norm(xpert-xx)/np.linalg.norm(xx))
 conds.append(np.linalg.cond(A))
ax.loglog(eps,relative,color=ORANGE,lw=2.5,label='Erro relativo em $x$')
ax.loglog(eps,delta*np.array(conds)/np.linalg.norm(np.array([2.,2.])),ls='--',color=BLUE,lw=1.8,label='Escala de amplificação condicionada')
ax.set_xlabel(r'Perturbação estrutural $\varepsilon$');ax.set_ylabel('Magnitude relativa (escala log)')
ax.grid(alpha=.2,which='both');ax.set_title('Sistemas quase singulares amplificam perturbações');ax.legend(frameon=False,fontsize=8.5)
save(fig,'condicionamento_perturbacao.pdf')

# 8. Linear versus quadratic choice under a capacity constraint
fig,axes=plt.subplots(1,2,figsize=(9.4,4.1))
x=np.linspace(0,3.4,220);y=np.linspace(0,4.5,220);X,Y=np.meshgrid(x,y)
allowed=(X+2*Y<=8)&(3*X+Y<=9)
Z1=np.ma.masked_where(~allowed,5*X+4*Y)
im=axes[0].contourf(X,Y,Z1,levels=18,cmap='Blues')
axes[0].scatter([2],[3],s=40,color=ORANGE);axes[0].set_title('Objetivo linear: máximo no vértice')
style(axes[0],(0,3.3),(0,4.3),equal=True)
w=np.linspace(0,1,200);Z2=4*w**2+2*w*(1-w)+2*(1-w)**2
axes[1].plot(w,Z2,color=BLUE,lw=2.3);axes[1].scatter([.25],[1.75],color=ORANGE,s=40)
axes[1].set_title('Objetivo quadrático: mínimo interior');style(axes[1],(0,1),(1.65,4.2),xlabel='$w_1$',ylabel='Variância')
fig.suptitle('A forma da função objetivo altera a geometria da decisão',fontsize=12)
fig.tight_layout();save(fig,'linear_versus_quadratico.pdf')

print('8 figuras vetoriais criadas em',OUT)
