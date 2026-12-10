---
type: Requisito Funcional
codigo: RF-022
codigo_original: RF22
title: Pesquisar agendamento por placa do veículo
description: O Lava-jato deve poder pesquisar um agendamento específico informando a placa do veículo.
tags: [requisito-funcional, pesquisa, agendamento, veiculo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) pesquise um [Agendamento](../entidades/agendamento.md) específico informando a placa do [Veículo](../entidades/veiculo.md).[^requisitos] (localização: tabela RF, linha RF22)

# Critérios de aceitação

* A busca deve localizar agendamentos vinculados ao lava-jato solicitante cujo veículo associado corresponda à placa informada.

# Rastreabilidade

* Envolve as entidades [Agendamento](../entidades/agendamento.md), [Veículo](../entidades/veiculo.md) e [Lava-jato](../entidades/lava-jato.md).
* Sem regra de negócio específica nas fontes atuais.

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
