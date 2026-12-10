---
type: Requisito Funcional
codigo: RF-020
codigo_original: RF20
title: Pesquisar lava-jatos por localidade e proximidade
description: O Cliente deve poder pesquisar estabelecimentos de lava-jato por localidade e proximidade.
tags: [requisito-funcional, pesquisa, lava-jato, geolocalizacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) pesquise estabelecimentos de [Lava-jato](../entidades/lava-jato.md) por localidade e proximidade.[^requisitos] (localização: tabela RF, linha RF20)

# Critérios de aceitação

* A pesquisa utiliza dados de endereço e coordenadas geográficas (`latitude`, `longitude`) cadastrados para o lava-jato.
* Os critérios de filtragem por localidade e cálculo/raio de proximidade dependem de definição em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md).

# Rastreabilidade

* Envolve as entidades [Lava-jato](../entidades/lava-jato.md) e [Cliente](../entidades/cliente.md).
* Relacionado a [RF-023](./rf-023-integracao-mapas-geolocalizacao.md). Sem regra de negócio específica nas fontes atuais ([PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md)).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
