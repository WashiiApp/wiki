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
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
---

# Descrição

O sistema deve permitir que o [Lava-jato](../atores/lava-jato.md) cadastre, atualize e gerencie [Serviços](../entidades/servico.md) contendo nome, descrição, status ativo (`true`/`false`) e [categoria de serviço](../glossario/categoria-de-servico.md) (como lavagem, polimento, higienização e outras).[^requisitos] [^minimundo] (localização: tabela RF, linha RF08; minimundo parágrafo 5)

# Critérios de aceitação

* Cada serviço pertence ao catálogo do lava-jato que o cadastrou e possui nome único por estabelecimento (`409 Conflict` em `PUT .../servicos/{servicoId}`).[^contrato-lava-jato-controller]
* O contrato `LavaJatoController` expõe `POST`, `GET` (lista e detalhe), `PUT`, `DELETE` e `PATCH .../status` em `/lavajatos/{lavaJatoId}/servicos` (com `categoriaServicoId` obtida de `GET /categorias-servicos`), mas cria o serviço inicialmente sem preços ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)), deixa dúvidas sobre `DELETE` físico vs. `PATCH .../status` ([PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)) e retorna `500` em `PATCH .../status` sem token ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).[^contrato-lava-jato-controller] [^contrato-categoria-servico-controller] (localização: `LavaJatoController` seção Serviços; `CategoriaServicoController`)
* A definição da lista de categorias de serviço ("etc.") está em aberto em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md), e o impacto de `status ativo = false` em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Rastreabilidade

* Complementado por [RF-009](./rf-009-customizacao-preco-duracao-servico.md), regido por [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md), e sujeito a [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) na seleção em agendamentos.
* Envolve as entidades [Serviço](../entidades/servico.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-categoria-servico-controller]: [Contrato de API - CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)
