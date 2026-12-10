---
type: Requisito Funcional
codigo: RF-027
title: Consultar notificações e marcar como lidas
description: Clientes e Lava-jatos devem poder listar suas notificações com filtro por leitura e paginação e marcá-las como lidas.
tags: [requisito-funcional, notificacao, leitura, paginacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que [Clientes](../atores/cliente.md) e [Lava-jatos](../atores/lava-jato.md) consultem as [Notificações](../entidades/notificacao.md) destinadas à sua conta (`GET /notificacoes/cliente/{clienteId}` e `GET /notificacoes/lava-jato/{lavaJatoId}`), com filtro opcional por status de leitura (`lida`) e paginação (`page`, `size`), bem como atualizem uma notificação para lida (`PATCH /notificacoes/{id}/ler`).[^contrato-notificacao-controller] (localização: seções Consulta de notificações e Leitura)

# Critérios de aceitação

* Quando `page` e `size` são omitidos na consulta, o sistema deve retornar a lista completa de `NotificacaoResponse` (`id`, `agendamentoId`, `titulo`, `mensagem`, `data`, `hora`, `lida`, `tipoRemetente`, `createdAt`); quando ao menos um parâmetro de paginação é informado, deve retornar uma página Spring (padrão 20 itens, máximo 100).[^contrato-notificacao-controller] (localização: seção Consulta de notificações)
* A operação `PATCH /notificacoes/{id}/ler` deve retornar `200 OK` com `lida: true` no `NotificacaoResponse`.[^contrato-notificacao-controller] (localização: seção Leitura)
* **Pendência em aberto:** A configuração atual do backend deixa essas rotas públicas quando não há token Bearer (validando titularidade apenas se um token for enviado), em conflito com [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).

# Rastreabilidade

* Regido por [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Complementa [RF-019](./rf-019-geracao-notificacoes-agendamento.md) e responde à lacuna de leitura registrada em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md).
* Envolve as entidades [Notificação](../entidades/notificacao.md) e [Agendamento](../entidades/agendamento.md).

[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
