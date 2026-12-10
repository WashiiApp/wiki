---
type: Requisito Funcional
codigo: RF-016
codigo_original: RF16
title: Visualizar e filtrar histórico de agendamentos por status
description: Clientes e Lava-jatos devem poder visualizar o histórico de todos os seus agendamentos e filtrá-los por status.
tags: [requisito-funcional, agendamento, historico, filtro]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que [Clientes](../atores/cliente.md) e [Lava-jatos](../atores/lava-jato.md) visualizem o histórico de todos os seus [Agendamentos](../entidades/agendamento.md) e os filtrem por status.[^requisitos] (localização: tabela RF, linha RF16)

# Critérios de aceitação

* Cada ator deve visualizar somente os agendamentos vinculados à sua conta ou estabelecimento.
* O filtro por status deve contemplar os estados válidos definidos para o agendamento ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).

# Rastreabilidade

* Envolve as entidades [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).
* Relacionado à política de acesso por linha em [RNF-002](./rnf-002-seguranca-rls.md) e preservação de histórico em [RNF-005](./rnf-005-soft-delete.md). Sem regra de negócio específica além do ciclo de vida em [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
