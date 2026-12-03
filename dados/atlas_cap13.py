"""Atlas gráfico do Capítulo 13: recompõe PDFs vetoriais sem rasterização."""
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parent.parent
fig=ROOT/'figuras/cap13_leontief'
files=[('rede_insumos_3setores.pdf','1 — Rede de requisitos técnicos (2015)'),
       ('mapa_calor_2015.pdf','2 — Matriz de coeficientes (2015)'),
       ('demanda_producao.pdf','3 — Demanda hipotética e produção requerida'),
       ('multiplicadores_recorte.pdf','4 — Multiplicadores parciais'),
       ('decomposicao_efeitos.pdf','5 — Choque: demanda, efeitos diretos e indiretos'),
       ('convergencia_neumann.pdf','6 — Convergência da série de Leontief')]
allpages=fitz.open()
for fn,title in files:
    original=fitz.open(fig/fn); src=original[0]
    out=allpages.new_page(width=842,height=595)
    out.draw_rect(fitz.Rect(0,0,842,595),color=None,fill=(1,1,1))
    out.insert_text((44,41),title,fontsize=20,fontname='helv',color=(.07,.42,.58))
    out.draw_line((44,53),(798,53),color=(.9,.55,.2),width=2)
    rect=fitz.Rect(48,65,794,535)
    scale=min(rect.width/src.rect.width,rect.height/src.rect.height)
    wd=src.rect.width*scale;ht=src.rect.height*scale
    target=fitz.Rect(rect.x0+(rect.width-wd)/2,rect.y0+(rect.height-ht)/2,
                     rect.x0+(rect.width+wd)/2,rect.y0+(rect.height+ht)/2)
    out.show_pdf_page(target,original,0)
    out.insert_text((46,563),'IBGE 2015 (Tabela 14) apenas nos coeficientes; vetores de demanda e choques são didáticos.',fontsize=10,color=(.35,.4,.45))
    original.close()
name=ROOT.parent/'Atlas_Grafico_Leontief_V14.pdf'
allpages.save(name,garbage=4,deflate=True)
allpages.close()
print(name)
