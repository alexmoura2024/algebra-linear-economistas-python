# Proveniência dos dados — capítulo 15 (V16)

**Fonte histórica:** J. W. Longley (1967), *An Appraisal of Least Squares Programs for the Electronic Computer from the Point of View of the User*, Journal of the American Statistical Association, v. 62, p. 819–841. Dados públicos de macroeconomia dos Estados Unidos, 16 observações anuais (1947–1962).

**Origem técnica do CSV:** `statsmodels.datasets.longley.load_pandas().data` da biblioteca Statsmodels, exportado sem modificação das variáveis ou dos registros para `dados/longley_1947_1962.csv` (ordem das linhas preservada). Veja https://www.statsmodels.org/stable/datasets/generated/longley.html e https://www.nist.gov/itl/sed/statistical-reference-datasets/strd-background-information/linear-regression . Statsmodels descreve os dados como domínio público.

**Colunas:** TOTEMP (total de empregados), GNPDEFL (deflator do PNB), GNP (PNB), UNEMP (desempregados), ARMED (forças armadas), POP (população), YEAR (ano). Respeitar convenções e unidades históricas originais; no estudo usamos `GNP/1000` e `UNEMP/1000`, reescalagens transparentes.

**Modelo descritivo usado:** TOTEMP ~ intercepto + GNP/1000 + UNEMP/1000, n=16, p=3. Não é modelo estrutural nem de previsão atual. O capítulo compara o problema de condicionamento do design completo com seis regressoras; não se atribui ao Brasil nenhum parâmetro calculado aqui.

**Reprodução sem internet:** `python dados/analise_mqo_v16.py` (NumPy, pandas, SymPy); `python dados/grafico_cap15.py` (NumPy, pandas, Matplotlib); `python dados/validacao_cap15.py`.

**Limitações:** dados de apenas 16 anos, multicolinearidade importante nas seis regressoras, séries temporais com tendências e fatores omitidos, ausência de identificação causal, necessidade de análise de erros serialmente correlacionados e mudanças de regime. A ortogonalidade residual é uma propriedade dos mínimos quadrados, não um teste de exogeneidade.
