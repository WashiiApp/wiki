---
type: Requisito Funcional
codigo: RF-014
codigo_original: RF14
title: Permitir cancelamento de agendamento pelo cliente
description: O sistema deve permitir que o Cliente cancele um agendamento.
tags: [requisito-funcional, agendamento, cancelamento, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) cancele um [Agendamento](../entidades/agendamento.md).[^requisitos] (localização: tabela RF, linha RF14)

# Critérios de aceitação

* A transição para o status `cancelado` pode ser executada pelo cliente conforme [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
* A existência de prazo mínimo de antecedência ou restrição por status atual consta em [PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md).

# Rastreabilidade

* Regido por [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Cliente](../entidades/cliente.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
