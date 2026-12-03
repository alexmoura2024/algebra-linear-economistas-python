# Proveniência empírica — Leontief V14

Fonte primária: IBGE, *Matriz de Insumo-Produto: Brasil 2015*, Contas Nacionais 62, Rio de Janeiro, 2018.
URL pública: https://biblioteca.ibge.gov.br/visualizacao/livros/liv101604.pdf
Tabela 14: "Matriz dos coeficientes técnicos intersetoriais — Matriz D.Bn — 2015", nível 12.
Recorte: linhas e colunas 01 Agropecuária, 02 Indústrias extrativas, 03 Indústrias de transformação, nesta ordem; seis casas decimais publicadas.
O CSV `ibge_2015_recorte_DBn_3x3.csv` é transcrição manual do recorte (9 valores), preservando a ordem linha-fornecedora, coluna-utilizadora. Não se trata de uma matriz agregada 3x3 produzida pelo IBGE. O operador original 12x12 contém outros setores que foram omitidos no estudo.

Verificações: somas das colunas 0.248060, 0.165821 e 0.391596. `numpy.linalg.eigvals(A)`: raio espectral ≈ 0.3418389402.

### Diferenciação indispensável
- **Dado observado/publicado:** A_3 (9 coeficientes técnicos nacionais de 2015) da tabela 14 do IBGE.
- **Dados construídos para aula:** demanda final d=(100,80,120), choque Δd=(0,0,10), valores x, multiplicadores e decomposições gerados pela inversa do recorte.
- **Limitação:** (I-A_3)^(-1) não é a submatriz 3x3 da inversa oficial completa (I-A_12)^(-1). Modelos com corte excluem vias indiretas pelos demais nove setores. Não interpretar os resultados como multiplicadores nacionais completos, PIB, emprego, projeções para 2026 ou resultados econométricos.

A tabela 11 Bn (produto × atividade) é distinta da tabela 14 D.Bn (atividade × atividade). Os valores deste arquivo foram extraídos de **D.Bn**, não de Bn.
