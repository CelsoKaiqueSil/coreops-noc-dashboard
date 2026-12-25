# CoreOps em PySpark

O caderno [`coreops_pyspark.ipynb`](coreops_pyspark.ipynb) refaz o pipeline do projeto em PySpark, no formato do
Databricks. Os testes comparam incidentes, indicadores e qualidade com os resultados da versão em Pandas.

## O que muda em relação ao Pandas

| Etapa | Pandas | PySpark |
| --- | --- | --- |
| Tirar repetidos | `drop_duplicates` | `row_number` em uma janela, que define qual linha fica |
| Ligar ao inventário | `merge` e um laço para as exceções | Dois `join` com `broadcast` |
| Montar incidentes | Laço, linha por linha | `lag` e `first`, em paralelo por link |
| Gravar | CSV | Tabelas Delta |

Para esta amostra, de 35 eventos, o Pandas é a escolha certa. O Spark passa a valer quando os dados não cabem em uma
máquina. O passo 9 do caderno roda as mesmas regras sobre 330 mil eventos.

## Execução no Databricks

O caderno rodou inteiro no Databricks Free Edition em 25/12/2026. A imagem mostra o fim dessa execução.

![Fim do caderno no Databricks: 330 mil eventos viraram 210 mil incidentes, e a tabela Delta de indicadores](execucao_databricks.png)

As saídas salvas dentro do caderno são de outra execução, em um computador, com Spark 4.3.

## Rodar no Databricks

1. Em **Workspace**, escolha **Create > Git folder** e cole o endereço deste repositório.
2. Abra `databricks/coreops_pyspark.ipynb`.
3. Clique em **Run all**.

## Rodar no computador

É preciso ter o Java 17 ou mais novo.

```bash
python -m pip install -e ".[dev,spark]"
python -m pytest tests/test_spark.py -q
```
