"""Atlas gráfico V17: reúne PDFs vetoriais do capítulo 16, preservando qualidade.
Necessita PyMuPDF (fitz). Executar: python dados/atlas_cap16.py
"""
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parent.parent
F=ROOT/'figuras/cap16_otimizacao'
OUT=ROOT/'Atlas_Grafico_Otimizacao_V17.pdf'
figs=[
 ('01 | Fronteira de produção e iso-lucro','lp_regiao_viavel.pdf'),
 ('02 | Sensibilidade de valor e capacidade','preco_sombra_sensibilidade.pdf'),
 ('03 | Dualidade e preços-sombra','dual_precos_sombra.pdf'),
 ('04 | Otimização quadrática com restrições','quadratica_curvas_nivel.pdf'),
 ('05 | Geometria das condições KKT','kkt_gradientes.pdf'),
 ('06 | Carteira de variância mínima','carteira_variancia.pdf'),
 ('07 | Condicionamento matricial','condicionamento_perturbacao.pdf'),
 ('08 | Otimização linear versus quadrática','linear_versus_quadratico.pdf'),
]
doc=fitz.open(); W,H=fitz.paper_size('a4')
for i,(label,file) in enumerate(figs):
 if i%2==0:
  page=doc.new_page(width=W,height=H)
  page.draw_rect(fitz.Rect(0,0,W,15),color=None,fill=(.07,.42,.58))
  page.insert_text((46,47),'ATLAS GRÁFICO  |  ÁLGEBRA LINEAR PARA ECONOMISTAS',fontsize=12,color=(.08,.17,.26),fontname='hebo')
  page.insert_text((46,H-28),'V17  •  Modelos hipotéticos, figuras geradas por Python  •  Alex Sander de Moura',fontsize=8,color=(.3,.39,.45))
 y=75+(i%2)*365
 page.insert_text((47,y),label,fontsize=12,fontname='hebo',color=(.07,.42,.58))
 src=fitz.open(F/file)
 srcpage=src[0]
 src_rect=srcpage.rect
 target=fitz.Rect(45,y+20,W-45,y+340)
 # preserve original vector content using show_pdf_page.
 page.show_pdf_page(target,src,0,keep_proportion=True)
 src.close()
doc.save(OUT,garbage=4,deflate=True)
print(OUT,'páginas:',len(doc))
