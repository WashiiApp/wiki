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
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Descrição

O sistema deve validar e impedir a realização de um [Agendamento](../entidades/agendamento.md) caso o [Lava-jato](../entidades/lava-jato.md) atinja ou ultrapasse sua [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) no horário escolhido.[^requisitos] [^minimundo] (localização: tabela RF, linha RF13; minimundo parágrafo 6)

# Critérios de aceitação

* A validação considera atendimentos ativos conforme [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* A definição da janela de sobreposição (início versus duração total) está pendente em [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md).
* O bloqueio otimista (`@Version`) implementado em [Agendamento](../entidades/agendamento.md) ([RNF-010](./rnf-010-controle-concorrencia-otimista-agendamento.md)) protege apenas alterações de status no mesmo registro e não impede, por si só, que duas novas reservas simultâneas ultrapassem a capacidade simultânea ([PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).[^acid-cap] (localização: Resultado, parágrafo 2)

# Rastreabilidade

* Regido por [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
