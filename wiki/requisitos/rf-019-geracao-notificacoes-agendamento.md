---
type: Requisito Funcional
codigo: RF-019
codigo_original: RF19
title: Gerar notificações vinculadas a agendamento
description: O sistema deve gerar notificações vinculadas a um agendamento específico com título, mensagem, data, hora, leitura e remetente.
tags: [requisito-funcional, notificacao, agendamento]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Descrição

O sistema deve gerar [Notificações](../entidades/notificacao.md) vinculadas a um [Agendamento](../entidades/agendamento.md) específico, contendo título, mensagem, data, hora, status de leitura (`true`/`false`) e remetente ([Cliente](../atores/cliente.md) ou [Lava-jato](../atores/lava-jato.md)).[^requisitos] [^minimundo] (localização: tabela RF, linha RF19; minimundo parágrafo 7)

# Critérios de aceitação

* Toda notificação deve estar associada a um único agendamento e identificar se o remetente é `cliente` ou `lava-jato`.
* A leitura e a marcação como lida são especificadas em [RF-027](./rf-027-consultar-marcar-leitura-notificacoes.md) a partir do contrato `NotificacaoController`, que não expõe endpoint `POST` para envio manual; dúvidas sobre envio manual permanecem em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md).[^contrato-notificacao-controller]

# Rastreabilidade

* Regido por [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Envolve as entidades [Notificação](../entidades/notificacao.md) e [Agendamento](../entidades/agendamento.md).
* Relacionado a [RF-027](./rf-027-consultar-marcar-leitura-notificacoes.md) e [RNF-004](./rnf-004-comunicacao-tempo-real.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
