---
type: Requisito Funcional
codigo: RF-008
codigo_original: RF08
title: Gerenciar serviços do lava-jato
description: O Lava-jato deve poder cadastrar, atualizar e gerenciar serviços com nome, descrição, status ativo e categoria.
tags: [requisito-funcional, servico, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) cadastre, atualize e gerencie [Serviços](../entidades/servico.md) contendo nome, descrição, status ativo (`true`/`false`) e [categoria de serviço](../glossario/categoria-de-servico.md) (como lavagem, polimento, higienização e outras).[^requisitos] [^minimundo] (localização: tabela RF, linha RF08; minimundo parágrafo 5)

# Critérios de aceitação

* Cada serviço pertence ao catálogo do lava-jato que o cadastrou.
* A definição da lista de categorias de serviço ("etc.") está em aberto em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md), e o impacto de `status ativo = false` em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Rastreabilidade

* Complementado por [RF-009](./rf-009-customizacao-preco-duracao-servico.md) e sujeito a [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) na seleção em agendamentos.
* Envolve as entidades [Serviço](../entidades/servico.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
