---
type: Requisito Funcional
codigo: RF-021
codigo_original: RF21
title: Pesquisar serviços por categorias
description: O Cliente deve poder pesquisar serviços de lava-jatos por categorias.
tags: [requisito-funcional, pesquisa, servico, categoria]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) pesquise [Serviços](../entidades/servico.md) de lava-jatos por [categorias de serviço](../glossario/categoria-de-servico.md) (ex.: lavagem, polimento, etc.).[^requisitos] (localização: tabela RF, linha RF21)

# Critérios de aceitação

* A pesquisa deve retornar serviços pertencentes à categoria informada.
* A definição fechada ou aberta da lista de categorias consta em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md).

# Rastreabilidade

* Envolve as entidades [Serviço](../entidades/servico.md) e [Lava-jato](../entidades/lava-jato.md).
* Sem regra de negócio específica nas fontes atuais.

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
