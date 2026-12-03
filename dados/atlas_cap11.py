"""Cria atlas vetorial independente, reusando os PDFs gerados pelo gráfico_cap11.py."""
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/'figuras'/'cap11_espectro'
OUTPUT=ROOT/'Atlas_Grafico_Autovalores_V12.pdf'
items=[
 ('autodirecoes.pdf','Direções próprias','Autovetores representam direções invariantes de uma transformação linear.'),
 ('trajetoria_crescimento.pdf','Dinâmica de dois setores','A combinação de modos próprios determina o percurso do sistema.'),
 ('regimes_estabilidade.pdf','Raio espectral e estabilidade','Modos com módulo abaixo de um decaem; sinais negativos alternam.'),
 ('jordan_crescimento.pdf','Autovalor repetido','Um bloco de Jordan pode crescer mesmo com raio espectral igual a um.'),
 ('ajuste_precos.pdf','Ajuste com defasagem','Preços oscilam em torno de um equilíbrio de uma regra afim.'),
 ('markov_convergencia.pdf','Cadeia de Markov','Participações aproximam-se de um autovetor estacionário normalizado.'),
 ('leontief_iterativo.pdf','Iteração de Leontief','Iterações computacionais convergem quando o raio espectral é menor que um.'),
 ('covariancia_eixos.pdf','Dispersão e componentes principais','Autovetores de matriz de covariância apontam eixos de dispersão.'),
]
doc=fitz.open(); W,H=595,842
for k in range(0,len(items),2):
 p=doc.new_page(width=W,height=H)
 p.draw_rect(fitz.Rect(0,0,W,69),fill=(.08,.17,.26),color=None)
 p.insert_text((35,27),'ÁLGEBRA LINEAR PARA ECONOMISTAS',fontname='hebo',fontsize=13,color=(1,1,1))
 p.insert_text((35,48),'ATLAS GRÁFICO · CAPÍTULO 11 · V12',fontname='helv',fontsize=9,color=(.9,.7,.34))
 for j in (0,1):
  name,title,desc=items[k+j]
  y=90+j*352
  p.insert_text((36,y),f'{k+j+1:02d}  {title}',fontname='hebo',fontsize=12,color=(.08,.4,.57))
  pdf=fitz.open(FIG/name)
  w,h=pdf[0].rect.width,pdf[0].rect.height
  maxw,maxh=530,255
  factor=min(maxw/w,maxh/h)
  rw,rh=w*factor,h*factor
  target=fitz.Rect((W-rw)/2,y+18,(W+rw)/2,y+18+rh)
  p.show_pdf_page(target,pdf,0)
  txtbox=fitz.Rect(38,y+279,W-38,y+321)
  p.insert_textbox(txtbox,desc,fontname='helv',fontsize=9,color=(.16,.22,.29))
  pdf.close()
 p.insert_text((35,817),f'Autor: Alex Sander de Moura · Gráficos originais gerados em Python · Página {k//2+1}/4',fontsize=7,color=(.4,.44,.48))
doc.save(OUTPUT,deflate=True)
print(OUTPUT, 'pages',doc.page_count)
