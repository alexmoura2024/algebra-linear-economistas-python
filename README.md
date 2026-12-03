# Álgebra Linear para Economistas — códigos Python

Material computacional complementar ao livro de Alex Sander de Moura. Base: prova editorial V23-R21 (dezembro de 2026). O repositório contém códigos, não o manuscrito nem o gabarito integral.

## Comece aqui

| Capítulo | Scripts | Notebook |
|---:|---|---|
| 01 | [Python](capitulos/cap01/) | [Jupyter/Colab](notebooks/cap01.ipynb) |
| 02 | [Python](capitulos/cap02/) | [Jupyter/Colab](notebooks/cap02.ipynb) |
| 03 | [Python](capitulos/cap03/) | [Jupyter/Colab](notebooks/cap03.ipynb) |
| 04 | [Python](capitulos/cap04/) | [Jupyter/Colab](notebooks/cap04.ipynb) |
| 05 | [Python](capitulos/cap05/) | [Jupyter/Colab](notebooks/cap05.ipynb) |
| 06 | [Python](capitulos/cap06/) | [Jupyter/Colab](notebooks/cap06.ipynb) |
| 07 | [Python](capitulos/cap07/) | [Jupyter/Colab](notebooks/cap07.ipynb) |
| 08 | [Python](capitulos/cap08/) | [Jupyter/Colab](notebooks/cap08.ipynb) |
| 09 | [Python](capitulos/cap09/) | [Jupyter/Colab](notebooks/cap09.ipynb) |
| 10 | [Python](capitulos/cap10/) | [Jupyter/Colab](notebooks/cap10.ipynb) |
| 11 | [Python](capitulos/cap11/) | [Jupyter/Colab](notebooks/cap11.ipynb) |
| 12 | [Python](capitulos/cap12/) | [Jupyter/Colab](notebooks/cap12.ipynb) |
| 13 | [Python](capitulos/cap13/) | [Jupyter/Colab](notebooks/cap13.ipynb) |
| 14 | [Python](capitulos/cap14/) | [Jupyter/Colab](notebooks/cap14.ipynb) |
| 15 | [Python](capitulos/cap15/) | [Jupyter/Colab](notebooks/cap15.ipynb) |
| 16 | [Python](capitulos/cap16/) | [Jupyter/Colab](notebooks/cap16.ipynb) |

## Executar localmente

Use Python 3.10 ou superior. A partir da raiz do repositório:

```bash
python -m pip install -r requirements.txt
python capitulos/cap01/bloco_01.py
python verificar_blocos.py
```

No Google Colab, use Arquivo > Abrir notebook > GitHub e informe o endereço deste repositório. Cada notebook reúne os blocos do respectivo capítulo. Se precisar, instale as dependências com `%pip install numpy scipy sympy pandas matplotlib`.

## Exemplos ampliados e figuras

Os scripts em `dados/` mantêm os caminhos originais do projeto. Execute a partir da raiz. Exemplos: `python dados/analise_leontief_v14.py`, `python dados/analise_mqo_v16.py`, `python dados/grafico_cap14.py`. Os geradores criam PDFs em `figuras/` (não versionados); rode o gerador antes do respectivo atlas ou de validações que verificam figuras. Auditores que dependem do manuscrito LaTeX ou gabarito não foram incluídos.

## Dados e condições de uso

- IBGE, Matriz de Insumo-Produto: Brasil 2015 (2018), tabela 14: nove coeficientes transcritos, com atribuição e limites em `dados/PROVENIENCIA_IBGE_V14.md`. Não é a matriz completa. Demanda e choques são hipotéticos.
- Longley (1947–1962): dados históricos descritos como domínio público pela documentação do Statsmodels; veja `dados/PROVENIENCIA_LONGLEY_V16.md`.
- Os modelos de Markov e otimização são didáticos; consulte as notas de proveniência.
- Não foi atribuída uma licença de código aberto sem autorização específica do autor. A disponibilização pública não equivale a uma licença irrestrita de redistribuição. O livro e suas soluções completas não integram este pacote.

## Versão e erratas

Os hashes SHA-256 de cada bloco estão em `manifesto_blocos.csv`. O material não constitui recomendação de investimento, previsão econômica ou validação científica independente. Eventuais erros podem ser relatados pela área Issues do repositório.
