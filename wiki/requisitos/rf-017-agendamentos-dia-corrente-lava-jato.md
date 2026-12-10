---
type: Requisito Funcional
codigo: RF-017
codigo_original: RF17
title: Visualizar agendamentos do dia corrente ordenados por horário
description: O Lava-jato deve poder visualizar os agendamentos do dia corrente ordenados cronologicamente por horário.
tags: [requisito-funcional, agendamento, lava-jato, agenda]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) visualize os [Agendamentos](../entidades/agendamento.md) do dia corrente, ordenados cronologicamente por horário.[^requisitos] (localização: tabela RF, linha RF17)

# Critérios de aceitação

* A listagem deve considerar a data atual e ordenar os agendamentos em ordem crescente do atributo `hora`.

# Rastreabilidade

* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).
* Sem regra de negócio específica associada nas fontes atuais.

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
