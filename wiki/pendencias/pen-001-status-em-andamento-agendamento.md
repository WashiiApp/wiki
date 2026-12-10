---
type: Pendência
codigo: PEN-001
title: Status em andamento no ciclo de vida do agendamento
description: Contradição entre fontes sobre a existência e as transições do status em andamento no agendamento.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Pergunta

O status `em andamento` faz parte oficialmente do ciclo de vida do [Agendamento](../entidades/agendamento.md)? Em caso positivo, quais são todas as transições permitidas (por exemplo, `agendado` -> `em andamento` -> `concluído` ou `cancelado`) e ele também bloqueia a inativação/exclusão do veículo em [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)?

# Onde surgiu

* [Agendamento](../entidades/agendamento.md) e [Minimundo](../fontes/minimundo.md) (parágrafo 6) — listam apenas `agendado`, `concluído` ou `cancelado`.
* [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) — define nascimento como `agendado` e transição apenas para `concluído` ou `cancelado`.
* [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) — contabiliza atendimentos ativos com status `agendado` ou `em andamento`.
* [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) — permite que o lava-jato altere o status para `em andamento`, `concluído` ou `cancelado`.
* [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) — bloqueia inativação/exclusão de veículo apenas quando possui agendamento `agendado`.

# Opções

1. Incluir oficialmente `em andamento` no modelo conceitual e atualizar [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) para contemplar esse estado (incluindo se um atendimento `em andamento` ainda pode ser `cancelado`).
2. Manter apenas os três estados (`agendado`, `concluído`, `cancelado`) e ajustar [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) removendo `em andamento`.

# Impacto

Afeta diretamente a máquina de estados de [Agendamento](../entidades/agendamento.md), a validação de capacidade ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)), o bloqueio de veículos ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)), a alteração de status ([RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md)) e o filtro de histórico ([RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md)).
