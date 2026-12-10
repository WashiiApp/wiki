---
type: Requisito Funcional
codigo: RF-023
codigo_original: RF23
title: Integrar mapas e geolocalização para rotas
description: O sistema deve integrar-se a serviço de mapas e geolocalização para exibir o lava-jato e traçar rotas até o estabelecimento.
tags: [requisito-funcional, mapas, geolocalizacao, integracao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve integrar-se a um serviço de mapas e geolocalização para permitir que o [Cliente](../atores/cliente.md) visualize a localização do [Lava-jato](../entidades/lava-jato.md) e trace rotas de navegação até o estabelecimento.[^requisitos] (localização: tabela RF, linha RF23)

# Critérios de aceitação

* A exibição da localização utiliza as coordenadas (`latitude`, `longitude`) cadastradas para o lava-jato em [RF-003](./rf-003-cadastro-dados-lava-jato.md).
* O provedor de mapas/rotas e eventuais limites de uso não foram especificados ([PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md)).

# Rastreabilidade

* Envolve as entidades [Lava-jato](../entidades/lava-jato.md) e [Cliente](../entidades/cliente.md).
* Relacionado a [RF-020](./rf-020-pesquisa-lava-jatos-localidade-proximidade.md). Sem regra de negócio específica nas fontes atuais.

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
