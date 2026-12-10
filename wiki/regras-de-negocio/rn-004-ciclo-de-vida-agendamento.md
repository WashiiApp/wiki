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
---

# Regra

Quando um [Agendamento](../entidades/agendamento.md) é criado, então ele nasce obrigatoriamente com o status inicial `agendado`. Posteriormente, seu status pode transicionar para `concluído` exclusivamente por ação do [Lava-jato](../atores/lava-jato.md), ou para `cancelado` por ação de ambas as partes ([Cliente](../atores/cliente.md) ou [Lava-jato](../atores/lava-jato.md)).[^regras-de-negocio] [^minimundo] (localização: RN04; minimundo parágrafo 6)

# Exceções

* **Contradição registrada:** Esta regra não contempla a transição para `em andamento`, embora [RN-001](./rn-001-validacao-capacidade-simultanea.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) mencionem o status `em andamento` ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).
* **Lacuna:** Não há prazo mínimo de antecedência para cancelamento pelo cliente nem especificação sobre imutabilidade de agendamentos concluídos ou cancelados ([PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md)).

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — controla o atributo `status` e suas transições permitidas.

# Rastreabilidade

* Rege [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-012](../requisitos/rf-012-status-inicial-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
