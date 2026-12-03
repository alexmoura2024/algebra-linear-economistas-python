# Proveniência e limites — Capítulo 14 / V15

Todas as entradas de `P` (transição de estados de emprego) e `G` (mobilidade intergeracional) foram escolhidas pelo autor para fins pedagógicos. Não foram estimadas a partir da PNAD e não são transições reais do Brasil.

## Dados reais usados somente como contexto
- IBGE (2016), Suplemento de Mobilidade Sócio-ocupacional da PNAD 2014: 51,4% de ascensão em relação à mãe e 47,4% em relação ao pai, conforme release oficial: https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/9472-pnad-2014-nivel-de-escolarizacao-dos-pais-influencia-rendimento-dos-filhos
- IBGE (30/01/2026), PNAD Contínua 2025: taxas anuais de desocupação 2024=6,6% e 2025=5,6%, segundo retrospectiva oficial: https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/45759-pnad-continua-em-2025-taxa-anual-de-desocupacao-foi-de-5-6-enquanto-taxa-de-subutilizacao-foi-14-5
- IBGE, PNAD Contínua, metodologia de rotação amostral 1-2(5): https://www.ibge.gov.br/estatisticas/sociais/populacao/9173-pesquisa-nacional-por-amostra-de-domicilios-continua-trimestral.html

## Fontes matemáticas
- Norris, J. R. *Markov Chains*. Cambridge University Press, 1997.
- Shorrocks, A. F. The measurement of mobility. *Econometrica* 46(5), 1013–1024, 1978. DOI: 10.2307/1911433.

## Restrições metodológicas
Taxas agregadas de desocupação não são probabilidades de transição. Atribuir uma matriz a marginais observadas é problema subidentificado. Levantamentos domiciliares com rotatividade exigem pareamento, pesos e tratamento de atrito; a matriz de classificação formal/informal/desocupado aqui não inclui pessoas fora da força de trabalho. Mobilidade pais-filhos não equivale a Markov homogêneo no tempo; potências de uma matriz familiar têm interpretação adicional não suportada pelo suplemento PNAD 2014.
