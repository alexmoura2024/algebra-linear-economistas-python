"""Monta um atlas vetorial de figuras do Capítulo 15, 2 por página.
Requer PyMuPDF, além dos PDFs gerados por grafico_cap15.py.
"""
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parent.parent
FIG=ROOT/'figuras'/'cap15_mqo'
NAMES=[
('projecao_geometrica.pdf','Projeção ortogonal e resíduos'),
('ajuste_sintetico.pdf','Reta MQO e resíduos'),
('residuos_alavancagem.pdf','Diagnóstico de alavancagem'),
('condicionamento.pdf','Condicionamento numérico'),
('longley_emprego.pdf','Emprego e produto: Longley'),
('longley_residuos.pdf','Resíduos ao longo do tempo'),
('longley_valores_singulares.pdf','Decomposição singular de Longley'),
('ridge_caminho.pdf','Regularização ridge')]
OUT=ROOT/'Atlas_Grafico_MQO_V16.pdf'
W,H=fitz.paper_size('a4')
doc=fitz.open()
for j in range(0,len(NAMES),2):
    page=doc.new_page(width=W,height=H)
    page.draw_rect(fitz.Rect(0,0,W,14),color=None,fill=(0.071,0.424,0.58))
    page.insert_text((35,43),'Atlas gráfico | Capítulo 15 — MQO e Econometria',fontsize=14,color=(.078,.17,.26),fontname='hebo')
    for k in range(2):
        idx=j+k
        if idx>=len(NAMES):break
        name,title=NAMES[idx]
        top=70+k*372
        page.insert_text((35,top),f'{idx+1:02d}  {title}',fontsize=11,color=(.071,.424,.58),fontname='hebo')
        src=fitz.open(FIG/name)
        src_rect=src[0].rect
        target=fitz.Rect(34,top+10,W-34,top+315)
        page.show_pdf_page(target,src,0,keep_proportion=True)
        src.close()
    page.insert_text((35,H-20),'Alex Sander de Moura • Manuscrito de trabalho V16 • 2026',fontsize=8,color=(.35,.41,.45))
doc.save(OUT,garbage=4,deflate=True)
print(OUT, 'páginas',len(doc))
