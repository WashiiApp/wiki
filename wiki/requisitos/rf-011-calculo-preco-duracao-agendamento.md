---
type: Requisito Funcional
codigo: RF-011
codigo_original: RF11
title: Calcular preço total e duração total do agendamento
description: O sistema deve calcular automaticamente o preço total e a duração total do agendamento conforme os serviços e a categoria do veículo.
tags: [requisito-funcional, agendamento, precificacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve calcular automaticamente o preço total e a duração total do [Agendamento](../entidades/agendamento.md) com base nos [Serviços](../entidades/servico.md) selecionados e na [categoria de veículo](../glossario/categoria-de-veiculo.md) do [Veículo](../entidades/veiculo.md).[^requisitos] [^minimundo] (localização: tabela RF, linha RF11; minimundo parágrafos 5 e 6)

# Critérios de aceitação

* Cada serviço selecionado deve ter sua [Customização de Serviço](../entidades/customizacao-servico.md) consultada para a categoria do veículo ([RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).
* O uso da duração total no cálculo de ocupação simultânea e término do expediente está em aberto em [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md).

# Rastreabilidade

* Regido por [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Serviço](../entidades/servico.md) e [Veículo](../entidades/veiculo.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
