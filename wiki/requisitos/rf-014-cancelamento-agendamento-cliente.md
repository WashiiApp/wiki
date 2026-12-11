---
type: Requisito Funcional
codigo: RF-014
codigo_original: RF14
title: Permitir cancelamento de agendamento pelo cliente
description: O sistema deve permitir que o Cliente cancele um agendamento.
tags: [requisito-funcional, agendamento, cancelamento, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) cancele um [Agendamento](../entidades/agendamento.md).[^requisitos] (localização: tabela RF, linha RF14)

# Critérios de aceitação

* A transição para o status `cancelado` pode ser executada pelo cliente conforme [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
* O contrato `PATCH /agendamentos/{agendamentoId}/cancelar` confirma que não há corpo de requisição (sem motivo de cancelamento, [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)), valida titularidade do cliente autenticado e permite o cancelamento exclusivamente quando o agendamento está com status `AGENDADO` (`409 Conflict` caso esteja `CONCLUIDO` ou em outro estado, sem prazo mínimo de antecedência em [PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md)).[^contrato-agendamento-controller] (localização: seção Alteração de estado)
* O método `cancelarPeloCliente` (`AgendamentoService`) é protegido por [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) (`@Version`), com `@Retryable` (até duas novas tentativas em conflito de versão), resposta `409 Conflict` e invalidação do cache de horários disponíveis do lava-jato no Redis ([RNF-010](./rnf-010-controle-concorrencia-otimista-agendamento.md)).[^acid-cap] (localização: Resumo e Atividades realizadas, itens 3, 4, 6 e 8)

# Rastreabilidade

* Regido por [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Cliente](../entidades/cliente.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
