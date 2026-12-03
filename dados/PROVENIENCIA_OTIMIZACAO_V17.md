# Proveniência dos exemplos e gráficos — Capítulo 16 — V17

**Natureza dos dados:** TODOS os números dos problemas de otimização deste capítulo são **hipotéticos e didáticos**. Não representam estatísticas observadas, preços vigentes, retornos realizados, disponibilidade de recursos ou empresas reais. Não foi utilizada API externa nem consulta paga.

## Modelos cobertos
- PL de duas atividades: A=[[1,2],[3,1]], b=(8,9), c=(5,4); máximo em x=(2,3); lucro 22; multiplicadores (7/5,6/5).
- Sensibilidade do valor ótimo: b2=9, b1 variável; valores obtidos por `scipy.optimize.linprog` e confrontados com fórmula exata válida na base ativa.
- Dual linear: matrizes transpostas e desigualdades obtidas da formulação primal; certificado exato de dualidade fraca com igualdade no ótimo.
- Função quadrática de ajuste: `(x1-2)^2+2(x2-1)^2`, x1+x2<=2, x>=0; ponto ótimo (4/3,2/3) e valor 2/3.
- Carteira sintética: Σ=[[4,1],[1,2]], pesos somando 1 e não negativos; minimizador (1/4,3/4), variância 7/4. **Não** é aconselhamento financeiro.
- Sistema quase singular: Aε=[[1,1],[1,1+ε]], δ=1e-5, com efeitos de condicionamento de matriz. Figura quantitativa sintética.
- Comparação gráfica de objetivos lineares e quadráticos, usando os modelos acima.

## Reprodutibilidade
1. `python dados/validacao_cap16.py` — aritmética exata SymPy e verificação NumPy/SciPy.
2. `python dados/analise_otimizacao_v17.py` — soluções numéricas e resíduos relevantes.
3. `python dados/grafico_cap16.py` — recria oito PDFs vetoriais em `figuras/cap16_otimizacao/`.
4. `python dados/atlas_cap16.py` — reúne as figuras em um PDF vetorial, com `PyMuPDF`.
5. `python dados/validacao_integridade_v17.py` — verifica 16 capítulos e 372 pares enunciado/resposta.

## Limites
- Os preços-sombra são derivadas locais de valor *condicionadas* ao modelo e à estrutura ativa; não são preços de mercado observados.
- Não se estimam funções de produção, demanda, risco ou custos a partir de dados brasileiros neste capítulo.
- Não se efetua avaliação de bem-estar, impacto distributivo, externalidades ou causalidade econômica.
- A revisão de texto, provas e exercícios por especialista independente ainda não foi realizada.
