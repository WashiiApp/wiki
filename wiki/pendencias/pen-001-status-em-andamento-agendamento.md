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
  - { id: uc13, resource: /fontes/uc13-gerenciar-status-agendamento.md, title: Caso de Uso UC13 - Gerenciar Status do Agendamento }
  - { id: uc15, resource: /fontes/uc15-consultar-agendamentos-do-dia.md, title: Caso de Uso UC15 - Consultar Agendamentos do Dia }
  - { id: uc17, resource: /fontes/uc17-avaliar-servico-realizado.md, title: Caso de Uso UC17 - Avaliar Serviço Realizado }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Pergunta

O status `em andamento` faz parte oficialmente do ciclo de vida do [Agendamento](../entidades/agendamento.md)? Em caso positivo, quais são todas as transições permitidas (por exemplo, `agendado` -> `em andamento` -> `concluído` ou `cancelado`) e ele também bloqueia a inativação/exclusão do veículo em [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)?

# Onde surgiu

* [Agendamento](../entidades/agendamento.md) e [Minimundo](../fontes/minimundo.md) (parágrafo 6) — listam apenas `agendado`, `concluído` ou `cancelado`.
* [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) — define nascimento como `agendado` e transição apenas para `concluído` ou `cancelado`.
* [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) — contabiliza atendimentos ativos com status `agendado` ou `em andamento`.
* [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) — permite que o lava-jato altere o status para `em andamento`, `concluído` ou `cancelado`.
* [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) — bloqueia inativação/exclusão de veículo apenas quando possui agendamento `agendado`.
* [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) e [UC-015](../casos-de-uso/uc-015-consultar-agendamentos-do-dia.md) — reforçam apenas os três estados (`agendado`, `concluído` e `cancelado`), omitindo `em andamento`. Além disso, [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) emprega os termos `"realizado"` e `"pendentes"` (ver [PEN-016](./pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md)).
* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — declaram explicitamente `Enum (agendado, concluído ou cancelado)` para `status_agendamento`, omitindo `em andamento`.
* **Evidência nos contratos REST ([Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)):** `GET /agendamentos` e `PATCH /agendamentos/{agendamentoId}/status` aceitam exclusivamente os valores `AGENDADO`, `CANCELADO` e `CONCLUIDO`, reforçando a ausência do estado `em andamento` na implementação atual (aguardando apenas confirmação humana para encerramento).

# Opções

1. Incluir oficialmente `em andamento` no modelo conceitual e atualizar [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) para contemplar esse estado (incluindo se um atendimento `em andamento` ainda pode ser `cancelado`).
2. Manter apenas os três estados (`agendado`, `concluído`, `cancelado`) e ajustar [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) removendo `em andamento`.

# Impacto

Afeta diretamente a máquina de estados de [Agendamento](../entidades/agendamento.md), a validação de capacidade ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)), o bloqueio de veículos ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)), a alteração de status ([RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md)) e o filtro de histórico ([RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md)).
