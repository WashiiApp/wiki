---
type: Requisito Funcional
codigo: RF-006
codigo_original: RF06
title: Gerenciar veículos do cliente
description: O Cliente deve poder cadastrar, atualizar e gerenciar um ou mais veículos associados à sua conta.
tags: [requisito-funcional, cliente, veiculo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) cadastre, atualize e gerencie um ou mais [Veículos](../entidades/veiculo.md) associados à sua conta.[^requisitos] [^minimundo] (localização: tabela RF, linha RF06; minimundo parágrafo 4)

# Critérios de aceitação

* Veículos com agendamentos com status `agendado` não podem ser inativados nem excluídos da conta até a conclusão ou cancelamento do atendimento ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)).
* Os dados do veículo seguem a estrutura de [RF-007](./rf-007-dados-veiculo.md).

# Rastreabilidade

* Regido por [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md).
* Envolve as entidades [Veículo](../entidades/veiculo.md) e [Cliente](../entidades/cliente.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
