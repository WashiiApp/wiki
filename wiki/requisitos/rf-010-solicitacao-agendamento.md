---
type: Requisito Funcional
codigo: RF-010
codigo_original: RF10
title: Solicitar agendamento de serviços
description: O Cliente deve poder solicitar agendamentos escolhendo um veículo, um ou mais serviços, data e hora.
tags: [requisito-funcional, agendamento, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) solicite [Agendamentos](../entidades/agendamento.md) escolhendo um único [Veículo](../entidades/veiculo.md), um ou mais [Serviços](../entidades/servico.md), data e hora.[^requisitos] [^minimundo] (localização: tabela RF, linha RF10; minimundo parágrafo 6)

# Critérios de aceitação

* O veículo selecionado deve estar ativo ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)).
* Todos os serviços selecionados devem possuir customização para a categoria do veículo ([RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).
* A data e o horário devem respeitar o expediente do lava-jato ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)) e a capacidade simultânea ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).
* O agendamento deve ser criado com status inicial `agendado` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)).
* No contrato `POST /agendamentos` (`AgendamentoRequest`), o cliente deve informar `lavaJatoId`, `veiculoId`, `data`, `hora` e `servicoIds`, exigindo data e hora futuras ([RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md)), ao menos um serviço ativo do mesmo lava-jato sem duplicidades ([RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md)) e retornando `409 Conflict` se o horário exceder a capacidade.[^contrato-agendamento-controller] (localização: seção Criação e consulta)

# Rastreabilidade

* Regido por [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md) e [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md), [Veículo](../entidades/veiculo.md), [Serviço](../entidades/servico.md), [Lava-jato](../entidades/lava-jato.md) e [Cliente](../entidades/cliente.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
