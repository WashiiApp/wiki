---
type: Requisito Funcional
codigo: RF-013
codigo_original: RF13
title: Validar capacidade simultânea no agendamento
description: O sistema deve impedir a realização de agendamento caso o lava-jato atinja ou ultrapasse sua capacidade simultânea no horário.
tags: [requisito-funcional, agendamento, capacidade]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve validar e impedir a realização de um [Agendamento](../entidades/agendamento.md) caso o [Lava-jato](../entidades/lava-jato.md) atinja ou ultrapasse sua [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) no horário escolhido.[^requisitos] [^minimundo] (localização: tabela RF, linha RF13; minimundo parágrafo 6)

# Critérios de aceitação

* A validação considera atendimentos ativos conforme [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* A definição da janela de sobreposição (início versus duração total) está pendente em [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md).

# Rastreabilidade

* Regido por [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
