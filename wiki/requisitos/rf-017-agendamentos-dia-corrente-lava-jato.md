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
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) visualize os [Agendamentos](../entidades/agendamento.md) do dia corrente, ordenados cronologicamente por horário.[^requisitos] (localização: tabela RF, linha RF17)

# Critérios de aceitação

* A listagem deve considerar a data atual e ordenar os agendamentos em ordem crescente do atributo `hora`.
* No contrato `GET /agendamentos`, a consulta do dia é atendida pelos parâmetros de intervalo `dataInicio` e `dataFim`, retornando página ordenada por data, hora e ID em ordem crescente (com omissão de nome do cliente e serviços em `AgendamentoCriadoResponse`, ver [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-agendamento-controller] (localização: seção Criação e consulta, `GET /agendamentos`)

# Rastreabilidade

* Regido por [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
