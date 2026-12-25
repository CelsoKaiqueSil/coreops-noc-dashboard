# Evidências

Cada afirmação deste projeto pode ser conferida no próprio repositório.

| O que o projeto faz | Onde conferir |
| --- | --- |
| Remove ruído e duplicidade | [`quality_summary.json`](../data/processed/quality_summary.json) e testes do pipeline |
| Liga eventos ao inventário em camadas | Por host e interface e, se falhar, pelo circuito |
| Monta 21 incidentes, 9 deles ativos | [`incidents.csv`](../data/processed/incidents.csv) e [estudo analítico](../analysis/operational_analysis.md) |
| Gera o relatório semanal | [`weekly_report.py`](../src/coreops_demo/weekly_report.py), executado a cada mudança no GitHub Actions |

Os números vêm de uma amostra fictícia pequena, com data de referência fixa. Eles mostram que as regras funcionam, e
não o desempenho de uma operação real.
