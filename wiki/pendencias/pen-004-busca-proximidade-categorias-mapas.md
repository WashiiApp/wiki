---
type: Pendência
codigo: PEN-004
title: Critérios de busca por proximidade, categorias de serviço e provedor de mapas
description: Faltam regras de busca por localidade/proximidade, lista fechada de categorias de serviço e definição do provedor de mapas.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
---

# Pergunta

1. Na busca por localidade e proximidade ([RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md)), qual é a origem do cliente usada para distância (GPS do dispositivo ou endereço básico `cidade`/`estado`) e qual é o raio ou critério de ordenação?
2. A lista de [categorias de serviço](../glossario/categoria-de-servico.md) (`lavagem`, `polimento`, `higienização`, `etc.`) em [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md) e [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md) é uma enumeração fixa ou texto livre?
3. Qual serviço externo de mapas e rotas será integrado em [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)?

# Onde surgiu

* [Minimundo](../fontes/minimundo.md) (parágrafo 5) — usa termo vago `"etc."` para categorias de serviço.
* [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md) e [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md) — mantêm `"etc."` sem lista fechada.
* [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md) — sem regra de negócio de filtragem ou raio.
* [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md) — não especifica provedor nem modo de traçado de rota (embutido no app ou redirecionamento externo).
* **Atualização via contratos REST ([LavaJatoController](../fontes/contrato-lava-jato-controller.md) e [CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)):** `GET /lavajatos/proximos` define busca por coordenadas (`latitude` e `longitude` obrigatórias), `raioKm` (padrão 10 km, máximo 100 km) e `limite` (padrão 20, intervalo 1–100), retornando `distanciaMetros`; `GET /categorias-servicos` lista categorias sem enumerar valores fechados no contrato, e seguem ausentes busca por cidade/estado, busca global de serviços por categoria e provedor de mapas ([PEN-024](./pen-024-lacunas-endpoints-requisitos-contratos-api.md)).

# Opções

1. Padronizar lista fechada de categorias de serviço, definir busca por cidade/estado com ordenação por distância (Haversine/PostGIS usando coordenadas) com raio configurável, e escolher o provedor de mapas (ex.: Google Maps, OpenStreetMap/Leaflet).
2. Permitir categorias livres no cadastro de serviços e delegar rotas para link externo de mapas.

# Impacto

Afeta o modelo de dados de [Serviço](../entidades/servico.md), os critérios de busca de [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md) e [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md) e a arquitetura de integração de [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md).
