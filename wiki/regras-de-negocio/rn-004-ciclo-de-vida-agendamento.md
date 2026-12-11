---
type: Regra de Negócio
codigo: RN-004
codigo_original: RN04
title: Ciclo de Vida do Agendamento
description: Define o status inicial obrigatório do agendamento e quais atores podem realizar cada transição de estado.
tags: [regra-de-negocio, agendamento, status]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Regra

Quando um [Agendamento](../entidades/agendamento.md) é criado, então ele nasce obrigatoriamente com o status inicial `agendado`. Posteriormente, seu status pode transicionar para `concluído` exclusivamente por ação do [Lava-jato](../atores/lava-jato.md), ou para `cancelado` por ação de ambas as partes ([Cliente](../atores/cliente.md) ou [Lava-jato](../atores/lava-jato.md)).[^regras-de-negocio] [^minimundo] (localização: RN04; minimundo parágrafo 6)

O contrato REST `AgendamentoController` confirma exatamente esses três valores (`AGENDADO`, `CANCELADO` e `CONCLUIDO`), define que o cliente só pode cancelar quando o status é `AGENDADO` (`PATCH /agendamentos/{agendamentoId}/cancelar`) e que o lava-jato não pode retornar o status para `AGENDADO` (`PATCH /agendamentos/{agendamentoId}/status`), retornando `409 Conflict` para transições inválidas ou conflitos concorrentes.[^contrato-agendamento-controller] (localização: seções Criação e consulta e Alteração de estado) Para garantir consistência em alterações concorrentes de status, essas duas operações utilizam bloqueio otimista com `@Version`, até duas retentativas via `@Retryable` e invalidação do cache de horários disponíveis ([RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md)).[^acid-cap] (localização: Resumo e Atividades realizadas)

# Exceções

* **Contradição registrada:** Esta regra não contempla a transição para `em andamento`, embora [RN-001](./rn-001-validacao-capacidade-simultanea.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) mencionem o status `em andamento` ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)). O contrato REST reforça apenas `AGENDADO`, `CANCELADO` e `CONCLUIDO`.[^contrato-agendamento-controller]
* **Lacuna:** Não há prazo mínimo de antecedência para cancelamento pelo cliente no contrato (`PATCH .../cancelar`), que confirma apenas a terminalidade de `CONCLUIDO` ([PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md)).[^contrato-agendamento-controller]

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — controla o atributo `status` e suas transições permitidas.

# Rastreabilidade

* Rege [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-012](../requisitos/rf-012-status-inicial-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
