---
type: Requisito Não Funcional
codigo: RNF-005
codigo_original: RNF05
title: Implementar soft delete para preservação de histórico
description: O sistema deve implementar soft delete para preservar os registros originais no banco de dados e seus históricos.
tags: [requisito-nao-funcional, banco-de-dados, soft-delete, historico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve implementar [soft delete](../glossario/soft-delete.md), a fim de preservar os registros originais no banco de dados e seus históricos.[^requisitos] (localização: tabela RNF, linha RNF05)

# Critérios de aceitação

* Exclusões lógicas devem manter os registros históricos íntegros no banco de dados.
* A distinção ou equivalência entre o campo `status ativo` (`true`/`false`) e o mecanismo de soft delete está aberta em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Rastreabilidade

* Relacionado a [RF-006](./rf-006-gerenciamento-veiculos-cliente.md), [RF-016](./rf-016-historico-agendamentos-filtro-status.md), [RNF-003](./rnf-003-banco-postgresql.md) e [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md).
* Envolve potencialmente todas as entidades persistidas, em especial [Usuário](../entidades/usuario.md), [Veículo](../entidades/veiculo.md), [Serviço](../entidades/servico.md) e [Agendamento](../entidades/agendamento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
