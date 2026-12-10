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
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve permitir que o [Cliente](../atores/cliente.md) pesquise estabelecimentos de [Lava-jato](../entidades/lava-jato.md) por localidade e proximidade.[^requisitos] (localização: tabela RF, linha RF20)

# Critérios de aceitação

* A pesquisa utiliza dados de endereço e coordenadas geográficas (`latitude`, `longitude`) cadastrados para o lava-jato.
* O contrato `GET /lavajatos/proximos` especifica a busca por proximidade recebendo `latitude` e `longitude` obrigatórias, `raioKm` (padrão 10 km, máximo 100 km) e `limite` (padrão 20, intervalo 1–100), retornando cada estabelecimento com `distanciaMetros` ([RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md)).[^contrato-lava-jato-controller] (localização: seção Cadastro e busca, `GET /lavajatos/proximos`)
* Permanece ausente nos contratos atuais um filtro de busca textual por localidade (`cidade`/`estado`), registrado em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md) e [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).

# Rastreabilidade

* Regido por [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) e [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* Envolve as entidades [Lava-jato](../entidades/lava-jato.md) e [Cliente](../entidades/cliente.md).
* Relacionado a [RF-023](./rf-023-integracao-mapas-geolocalizacao.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
