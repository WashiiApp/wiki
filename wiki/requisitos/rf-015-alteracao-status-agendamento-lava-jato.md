---
type: Requisito Funcional
codigo: RF-015
codigo_original: RF15
title: Permitir alteração de status do agendamento pelo lava-jato
description: O sistema deve permitir que o Lava-jato altere o status de um agendamento para estados como em andamento, concluído ou cancelado.
tags: [requisito-funcional, agendamento, status, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) altere o status de um [Agendamento](../entidades/agendamento.md), citando como exemplos `em andamento`, `concluído` ou `cancelado`.[^requisitos] (localização: tabela RF, linha RF15)

**Contradição registrada:** Este requisito e [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) mencionam o status `em andamento`, enquanto o [Minimundo](../fontes/minimundo.md) e [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) listam apenas `agendado`, `concluído` e `cancelado` ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).

# Critérios de aceitação

* Apenas o lava-jato pode alterar o status do agendamento para `concluído` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)).
* O lava-jato também pode alterar o status para `cancelado` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)).

# Rastreabilidade

* Regido por [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e relacionado a [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
