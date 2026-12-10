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
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) pesquise um [Agendamento](../entidades/agendamento.md) específico informando a placa do [Veículo](../entidades/veiculo.md).[^requisitos] (localização: tabela RF, linha RF22)

# Critérios de aceitação

* A busca deve localizar agendamentos vinculados ao lava-jato solicitante cujo veículo associado corresponda à placa informada.
* No contrato `AgendamentoController`, a busca é atendida pelo parâmetro opcional `placaVeiculo` em `GET /agendamentos` (combinável com `status`, `dataInicio`, `dataFim` e `categoriaVeiculoId`).[^contrato-agendamento-controller] (localização: seção Criação e consulta, `GET /agendamentos`)

# Rastreabilidade

* Regido por [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md), [Veículo](../entidades/veiculo.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
