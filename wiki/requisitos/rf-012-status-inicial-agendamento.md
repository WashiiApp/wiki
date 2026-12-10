---
type: Requisito Funcional
codigo: RF-012
codigo_original: RF12
title: Registrar agendamento com status inicial agendado
description: O sistema deve registrar todo novo agendamento com o status inicial de agendado.
tags: [requisito-funcional, agendamento, status]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve registrar o [Agendamento](../entidades/agendamento.md) obrigatoriamente com o status inicial `agendado`.[^requisitos] [^minimundo] (localização: tabela RF, linha RF12; minimundo parágrafo 6)

# Critérios de aceitação

* Todo agendamento recém-criado recebe status `agendado` conforme [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).

# Rastreabilidade

* Regido por [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
* Envolve a entidade [Agendamento](../entidades/agendamento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
