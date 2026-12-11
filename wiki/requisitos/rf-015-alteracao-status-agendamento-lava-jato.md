---
type: Requisito Funcional
codigo: RF-015
codigo_original: RF15
title: Permitir alteração de status do agendamento pelo lava-jato
description: O sistema deve permitir que o Lava-jato altere o status de um agendamento para estados como em andamento, concluído ou cancelado.
tags: [requisito-funcional, agendamento, status, lava-jato]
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

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) altere o status de um [Agendamento](../entidades/agendamento.md), citando como exemplos `em andamento`, `concluído` ou `cancelado`.[^requisitos] (localização: tabela RF, linha RF15)

**Contradição registrada:** Este requisito e [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) mencionam o status `em andamento`, enquanto o [Minimundo](../fontes/minimundo.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e o contrato REST `AgendamentoController` (`PATCH /agendamentos/{agendamentoId}/status`) listam apenas `AGENDADO`, `CANCELADO` e `CONCLUIDO` ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).[^contrato-agendamento-controller] (localização: seção Alteração de estado)

# Critérios de aceitação

* Apenas o lava-jato pode alterar o status do agendamento para `concluído` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)).
* O lava-jato também pode alterar o status para `cancelado` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)), sem campo para motivo no payload de `PATCH .../status` ([PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)).[^contrato-agendamento-controller]
* O endpoint rejeita retorno para `AGENDADO` (`400 Bad Request`) e retorna `409 Conflict` em transição não permitida ou conflito concorrente.[^contrato-agendamento-controller]
* O método `atualizarStatus` (`AgendamentoService`) é protegido por [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) (`@Version`), com `@Retryable` (até duas novas tentativas em conflito de versão), resposta `409 Conflict` e invalidação do cache de horários disponíveis do lava-jato no Redis ([RNF-010](./rnf-010-controle-concorrencia-otimista-agendamento.md)).[^acid-cap] (localização: Resumo e Atividades realizadas, itens 3, 4, 6 e 8)

# Rastreabilidade

* Regido por [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), e relacionado a [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md).
* Envolve as entidades [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
