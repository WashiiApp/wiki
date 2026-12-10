---
type: Regra de Negócio
codigo: RN-005
codigo_original: RN05
title: Validação de Veículo Ativo
description: Impede o agendamento com veículo inativo e bloqueia inativação ou exclusão de veículo com agendamento ativo.
tags: [regra-de-negocio, veiculo, agendamento]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Regra

Se um [Veículo](../entidades/veiculo.md) estiver com status inativo (`ativo = false`), então o sistema deve impedir que o [Cliente](../atores/cliente.md) o selecione para um novo [Agendamento](../entidades/agendamento.md). Além disso, se um veículo possuir agendamentos com status `agendado`, então o sistema deve impedir que seu status seja alterado para inativo ou que o veículo seja excluído da conta até que o serviço seja `concluído` ou `cancelado`.[^regras-de-negocio] (localização: RN05)

# Exceções

* **Lacunas relacionadas:** A regra cita apenas o status `agendado` (não menciona explicitamente `em andamento`, conforme [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)). Também não há regra equivalente explícita para serviços ou lava-jatos com `ativo = false` ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)).

# Entidades afetadas

* [Veículo](../entidades/veiculo.md) — controla elegibilidade para seleção, inativação e exclusão.
* [Agendamento](../entidades/agendamento.md) — restringe seleção de veículo e impede alteração/exclusão do veículo enquanto ativo.

# Rastreabilidade

* Rege [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md) e [RF-010](../requisitos/rf-010-solicitacao-agendamento.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
