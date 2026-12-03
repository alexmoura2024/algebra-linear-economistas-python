"""Atlas vetorial do Capítulo 14 (V15). Todas as matrizes são SIMULADAS, salvo indicação.
Usar: python dados/grafico_cap14.py   (a partir da raiz do projeto).
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle
from matplotlib.colors import LinearSegmentedColormap

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'figuras'/'cap14_markov'; OUT.mkdir(parents=True,exist_ok=True)
P=np.array([[.8,.15,.2],[.15,.7,.25],[.05,.15,.55]])
G=np.array([[.7,.12,.05],[.25,.73,.25],[.05,.15,.7]])
p0=np.array([.5,.3,.2]); pi=np.array([39/86,16/43,15/86])
C_BLUE='#126C94';C_ORANGE='#E68A36';C_DARK='#142C42';C_GRAY='#526471'; C_GREEN='#34876F'
C_LIST=[C_BLUE,C_ORANGE,C_GREEN]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':13,
 'axes.labelcolor':C_DARK,'text.color':C_DARK,'axes.edgecolor':'#B5C3CD',
 'xtick.color':C_GRAY,'ytick.color':C_GRAY,'axes.spines.top':False,'axes.spines.right':False,
 'figure.facecolor':'white','axes.facecolor':'white', 'savefig.facecolor':'white'})

def save(fig,name):
 fig.savefig(OUT/name,bbox_inches='tight',pad_inches=.17)
 plt.close(fig)

def heatmap(M,name,labels,title,footer):
 fig,ax=plt.subplots(figsize=(7.6,5.0))
 fig.subplots_adjust(bottom=.23)
 cmap=LinearSegmentedColormap.from_list('economia',['#F1F8FB','#72B5CF','#126C94'])
 h=ax.imshow(M,vmin=0,vmax=.85,cmap=cmap)
 ax.set_xticks(range(3),[f'{x}' for x in labels]);ax.set_yticks(range(3),labels)
 ax.set_xlabel('Estado de origem (coluna)');ax.set_ylabel('Estado de destino (linha)')
 for (i,j),value in np.ndenumerate(M):
  ax.text(j,i,f'{value:.0%}',ha='center',va='center',size=14,weight='bold',color='white' if value>.46 else C_DARK)
 ax.set_title(title,pad=16,weight='bold')
 fig.colorbar(h,ax=ax,shrink=.75,label='Probabilidade condicional')
 fig.text(.5,.035,footer,ha='center',color=C_GRAY,size=8.7)
 save(fig,name)
heatmap(P,'mapa_transicoes.pdf',['Formal','Informal','Desocup.'],
        'Matriz de transição trimestral — exemplo hipotético','Colunas normalizadas: cada coluna soma 100%')

# Rede: setas sobre arcos, rótulos explícitos e laços de permanência.
fig,ax=plt.subplots(figsize=(9,5.4))
coords=np.array([[-1.8,.95],[1.8,.95],[0,-1.45]])
labels=['Formal','Informal','Desocup.']
for j,(x,y) in enumerate(coords):
 c=Circle((x,y),.47,fc='#EAF5F9',ec=C_BLUE,lw=2.5);ax.add_patch(c)
 ax.text(x,y,labels[j],ha='center',va='center',weight='bold',fontsize=10)
 for i in range(3):
  if i==j:continue
  A=coords[j];B=coords[i];d=B-A;unit=d/np.linalg.norm(d)
  start=A+.54*unit;end=B-.54*unit
  arrow=FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=13,
    connectionstyle='arc3,rad=.16',lw=1.8,color=C_LIST[j],alpha=.85)
  ax.add_patch(arrow)
  midpoint=(A+B)/2
  ort=np.array([-unit[1],unit[0]])
  offset=-.36  # arcos opostos: normal depende da direção da seta
  point=midpoint+offset*ort
  ax.text(*point,f'{P[i,j]:.0%}',fontsize=10,fontweight='bold',ha='center',va='center',
          bbox={'fc':'white','ec':'none','alpha':.94,'pad':1})
for j,(x,y) in enumerate(coords):
 off=[(-.75,.58),(.70,.58),(0,-.75)][j]
 ax.text(x+off[0],y+off[1],f'Permanece: {P[j,j]:.0%}',ha='center',va='center',
         size=9,color=C_LIST[j],weight='bold',bbox={'fc':'#F3F6F8','ec':'none','pad':3})
ax.set_xlim(-3.35,3.35);ax.set_ylim(-2.65,2.12);ax.set_aspect('equal');ax.axis('off')
ax.set_title('Transições condicionais — cadeia hipotética',weight='bold',pad=13)
save(fig,'rede_transicoes.pdf')

T=15; vals=np.vstack([np.linalg.matrix_power(P,t)@p0 for t in range(T+1)])
fig,ax=plt.subplots(figsize=(9,4.85))
for j,label in enumerate(['Formal','Informal','Desocupação']):
 ax.plot(range(T+1),100*vals[:,j],'-o',ms=3.4,lw=2.5,color=C_LIST[j],label=label)
 ax.axhline(100*pi[j],lw=1,linestyle='--',color=C_LIST[j],alpha=.45)
ax.set(xlabel='Trimestre simulado (t)',ylabel='Proporção da população fictícia (%)',title='Evolução das três categorias e respectivos limites')
ax.legend(ncol=3,loc='upper right');ax.grid(axis='y',color='#D8E0E7',lw=.6)
save(fig,'evolucao_estados.pdf')

err=np.abs(vals-pi).sum(axis=1)
rho=sorted((abs(x) for x in np.linalg.eigvals(P) if abs(x-1)>1e-9),reverse=True)[0]
fig,ax=plt.subplots(figsize=(8.5,4.9))
ax.semilogy(range(T+1),err,'-o',color=C_BLUE,lw=2.5,ms=4,label=r'$\|p_t-\pi\|_1$')
ax.semilogy(range(T+1),err[0]*rho**np.arange(T+1),'--',color=C_ORANGE,lw=2.2,label=r'$\|p_0-\pi\|_1|\lambda_2|^t$')
ax.set(xlabel='Trimestre simulado (t)',ylabel='Erro (escala log)',title='Convergência de uma cadeia estritamente positiva')
ax.legend();ax.grid(axis='y',color='#DDE4E9',lw=.7)
save(fig,'convergencia.pdf')

# simplex barycentric to Cartesian
A=np.array([0.,0.]);B=np.array([1.,0.]);D=np.array([.5,np.sqrt(3)/2])
def map_simplex(x):return x[0]*A+x[1]*B+x[2]*D
fig,ax=plt.subplots(figsize=(8.3,6.7))
poly=np.vstack([A,B,D,A]);ax.fill(poly[:,0],poly[:,1],fc='#F4F8FA',ec='#9DB8C5',lw=2)
for k,s0 in enumerate([np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.]),p0]):
 path=np.vstack([np.linalg.matrix_power(P,t)@s0 for t in range(13)])
 q=np.vstack([map_simplex(v) for v in path]);ax.plot(q[:,0],q[:,1],'-o',ms=3.0,lw=1.7,color=[C_BLUE,C_ORANGE,C_GREEN,'#9C669E'][k],alpha=.88,label=['100% Formal','100% Informal','100% Desocup.','Mistura inicial'][k]);ax.plot(*q[0],marker='o',markersize=7,color=[C_BLUE,C_ORANGE,C_GREEN,'#9C669E'][k])
ax.plot(*map_simplex(pi),marker='*',ms=18,color='#C44737',label='Distribuição estacionária')
for pt,lbl,ofs in zip([A,B,D],['F = 1','I = 1','D = 1'],[(-.09,-.06),(.01,-.06),(-.03,.04)]):ax.text(*(pt+ofs),lbl,fontsize=11,weight='bold')
ax.set(xlim=(-.14,1.18),ylim=(-.12,1.05),title='Convergência dentro do simplexo de probabilidades')
ax.legend(loc='center left',bbox_to_anchor=(1.,.55),fontsize=9);ax.set_aspect('equal');ax.axis('off')
save(fig,'simplexo_markov.pdf')

theta=np.linspace(.06,.66,160)
pif=(24*theta+3)/(36*theta+10)
pii=(12*theta+4)/(36*theta+10)
pid=3/(36*theta+10)
fig,ax=plt.subplots(figsize=(8.7,4.9))
for v,l,c in zip([pif,pii,pid],['Formal','Informal','Desocup.'],C_LIST):ax.plot(100*theta,100*v,lw=2.5,label=l,color=c)
for th,lbl in [(.2,r'$\theta=0{,}20$'),(.25,r'$\theta=0{,}25$')]:ax.axvline(100*th,color=C_GRAY,lw=1,ls=':',alpha=.8);ax.text(100*th+.8,51,lbl,rotation=90,fontsize=9)
ax.set(xlabel=r'Probabilidade trimestral hipotética $D\rightarrow F$ (%)',ylabel='Proporção estacionária (%)',title='Sensibilidade da distribuição estacionária')
ax.legend(loc='best');ax.grid(axis='y',color='#DDE4E9',lw=.6)
save(fig,'sensibilidade.pdf')

heatmap(G,'mobilidade_geracoes.pdf',['Baixo','Médio','Alto'],
        'Mobilidade entre gerações — tabela hipotética','Cada coluna condiciona a posição do filho à posição parental; não é transição temporal')

# different P same stationary, illustrative non-identifiability
Q=.5*np.eye(3)+.5*P
fig,axes=plt.subplots(1,2,figsize=(9,4.55),sharey=True)
for ax,M,name in zip(axes,[P,Q],['Matriz P','Matriz Q = (I+P)/2']):
 ax.bar(range(3),100*np.diag(M),color=C_LIST,width=.55)
 ax.set_xticks(range(3),['Formal','Informal','Desocup.'])
 ax.set_ylim(0,101);ax.set_title(name,weight='bold');ax.grid(axis='y',alpha=.2)
 for j,h in enumerate(np.diag(M)):ax.text(j,100*h+2,f'{h:.0%}',ha='center',fontsize=10)
axes[0].set_ylabel('Probabilidade de permanecer no estado (%)')
fig.suptitle('Mesma distribuição estacionária, diferentes fluxos',weight='bold',size=14,y=1.02)
save(fig,'mesma_estacionaria.pdf')
print('Geradas:',len(list(OUT.glob('*.pdf'))),'figuras; raio secundário:',rho)
