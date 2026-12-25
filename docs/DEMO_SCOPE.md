# Escopo da demonstração

Este repositório é uma demonstração independente, com dados fictícios. Ele não se conecta a nenhum sistema de cliente.

| Parte | Neste repositório | Em uma operação real |
| --- | --- | --- |
| ETL, matching e deduplicação | CSVs fictícios, Python e testes | Inventário e incidentes da operação |
| Interface | HTML/JS com dados locais | Autenticação, permissões e banco de dados |
| Relatórios | Excel de exemplo e estudo analítico | Modelos e exportações da empresa |
| SQL | Modelo analítico e views | Conexões e consultas internas |
| Coletas | Arquivos de exemplo | Integrações com tokens |

As metas de SLA são hipóteses didáticas. O instante de referência é fixo, para que todos cheguem aos mesmos números.

## Números da amostra

O arquivo `data/processed/quality_summary.json` registra 35 eventos de entrada, 1 ruído, 1 duplicidade, 33 eventos
enriquecidos e 21 incidentes.
