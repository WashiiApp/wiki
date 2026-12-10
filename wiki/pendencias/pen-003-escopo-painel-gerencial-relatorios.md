---
type: Pendência
codigo: PEN-003
title: Escopo do painel gerencial de relatórios operacionais
description: O requisito RF24 não detalha quais métricas, relatórios, filtros ou períodos devem compor o painel gerencial do lava-jato.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: uc19, resource: /fontes/uc19-gerar-relatorios-operacionais.md, title: Caso de Uso UC19 - Gerar Relatórios Operacionais }
---

# Pergunta

Quais indicadores, relatórios, filtros temporais e eventuais exportações devem compor o painel gerencial de relatórios operacionais previsto em [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md)?

# Onde surgiu

* [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) — menciona "painel gerencial de relatórios operacionais para os estabelecimentos do tipo lava-jato", sem detalhamento no minimundo nem regras de negócio associadas.
* **Atualização substancial via [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md):** A especificação de `UC19` define os filtros (período, status, serviço e categoria de veículo), indicadores (faturamento total, agendamentos por status, serviços mais solicitados, taxa de cancelamento e nota média), detalhamento tabular, exportação em PDF/CSV (`FA01`) e salvamento de filtros favoritos (`FA02`). Mantida em `draft` aguardando validação humana para encerrar e resolver os novos desdobramentos em [PEN-013](./pen-013-referencias-incorretas-rn-e-limite-periodo-relatorios.md) e [PEN-016](./pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md).

# Opções

1. Definir um conjunto mínimo de métricas deriváveis das entidades existentes (ex.: total de agendamentos por status e período, faturamento total com base em `preço total`, serviços mais solicitados, taxa de cancelamento e média de satisfação das avaliações).
2. Especificar requisitos adicionais ou regras de cálculo específicas (ex.: taxa de ocupação da capacidade simultânea, exportação CSV/PDF).

# Impacto

Sem essa definição, [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) não possui critérios objetivos de aceitação nem regras de cálculo rastreáveis.
