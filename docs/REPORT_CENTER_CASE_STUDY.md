# Central de Relatórios: estudo de caso

## Problema

Consolidar indicadores de chamados e monitoramento em Excel e em apresentações mensais exige escolher cliente e
período, conciliar fontes e manter o modelo visual. E uma coleta concluída não garante que os números estejam completos.

## Abordagem e decisões

```mermaid
flowchart LR
    A[Fontes ou CSV fictício] --> B[Coleta versionada]
    B --> C[Normalização e chamados únicos]
    C --> D[Cobertura e qualidade]
    D --> E[Conferência do coordenador]
    E --> F[Excel e apresentação]
    F --> G[Histórico com versão e manifesto]
```

- Escolha de um cliente, vários ou todos, sem desmarcar listas longas.
- Período e fonte sempre visíveis, para uma base antiga não parecer atual.
- SLA com elegíveis, cumpridos, violados e pendentes separados.
- Tempo fora do ar separado do prazo de atendimento do NOC.
- Coleta e arquivo com estados distintos: executar, validar, gerar, concluir ou falhar.
- A última base completa continua disponível quando uma fonte falha.
- A atualização agendada não depende do navegador aberto.
- Histórico, manifestos e verificação de backup ajudam a rastrear cada entrega.

## O que conferir neste portfólio

- [Service Desk Analytics](https://github.com/CelsoKaiqueSil/service-desk-analytics): indicadores, Excel e metodologia.
- [Zabbix Reporting Pipeline](https://github.com/CelsoKaiqueSil/zabbix-reporting-pipeline): agregação de métricas,
  picos e rejeições.

A Central completa não está publicada. Este texto documenta o raciocínio do produto.

## Como validar

Exemplo: 9 cumpridos, 1 violado e 2 pendentes dão **90%** entre 10 elegíveis, e não 75% entre 12 registros. Os
pendentes aparecem em um indicador próprio.

Critérios de aceite: contagem única conciliada, período coberto, planilha sem erros, fórmula documentada, arquivo
acessível no histórico e falha explícita.
