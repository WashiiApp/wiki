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
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) pesquise [Serviços](../entidades/servico.md) de lava-jatos por [categorias de serviço](../glossario/categoria-de-servico.md) (ex.: lavagem, polimento, etc.).[^requisitos] (localização: tabela RF, linha RF21)

# Critérios de aceitação

* A pesquisa deve retornar serviços pertencentes à categoria informada.
* O contrato `GET /categorias-servicos` lista as categorias disponíveis (`id` UUID, `nome`) e `GET /lavajatos/{lavaJatoId}/servicos` retorna os serviços de um estabelecimento específico (incluindo `categoriaServico`), mas ainda não existe endpoint global de busca de serviços por categoria entre estabelecimentos ([PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md)).[^contrato-categoria-servico-controller] [^contrato-lava-jato-controller]
* A definição fechada ou aberta da lista de categorias consta em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md).

# Rastreabilidade

* Regido por [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md).
* Envolve as entidades [Serviço](../entidades/servico.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-categoria-servico-controller]: [Contrato de API - CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
