---
type: Requisito Não Funcional
codigo: RNF-004
codigo_original: RNF04
title: Operar online com comunicação em tempo real
description: A aplicação web/API deve operar em ambiente online para permitir comunicação em tempo real entre clientes e lava-jatos.
tags: [requisito-nao-funcional, comunicacao, tempo-real]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

A aplicação web/API deve operar em ambiente online para permitir a comunicação em tempo real entre [Clientes](../atores/cliente.md) e [Lava-jatos](../atores/lava-jato.md).[^requisitos] [^minimundo] (localização: tabela RNF, linha RNF04; minimundo parágrafo 1)

# Critérios de aceitação

* Os eventos que exigem entrega em tempo real e o mecanismo técnico (ex.: WebSocket, Server-Sent Events ou polling) estão em aberto em [PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md).

# Rastreabilidade

* Relacionado a [RF-019](./rf-019-geracao-notificacoes-agendamento.md) e [RNF-001](./rnf-001-backend-spring-boot.md).
* Envolve a entidade [Notificação](../entidades/notificacao.md) e [Agendamento](../entidades/agendamento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
