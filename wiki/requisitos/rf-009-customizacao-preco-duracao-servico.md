---
type: Requisito Funcional
codigo: RF-009
codigo_original: RF09
title: Customizar preço e duração por categoria de veículo
description: O preço e a duração de cada serviço devem ser customizados por categoria de veículo, indicando inexistência de atendimento quando ausentes.
tags: [requisito-funcional, servico, precificacao, categoria]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Descrição

O sistema deve permitir que o preço e a duração de cada [Serviço](../entidades/servico.md) sejam customizados por [categoria de veículo](../glossario/categoria-de-veiculo.md). A ausência de customização deve indicar que o [Lava-jato](../atores/lava-jato.md) não atende aquela categoria com aquele serviço.[^requisitos] [^minimundo] (localização: tabela RF, linha RF09; minimundo parágrafo 5)

# Critérios de aceitação

* Se não houver registro de preço e duração para a categoria do veículo selecionado, o serviço deve ser bloqueado no agendamento e na consulta de horários disponíveis ([RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).[^contrato-lava-jato-controller]
* Os contratos REST gerenciam as customizações em `GET`, `POST`, `PUT` e `DELETE /lavajatos/{lavaJatoId}/servicos/{servicoId}/precos`, utilizando `categoriaVeiculoId` obtida de `GET /categorias-veiculos`, `duracao` (`"HH:mm:ss"`) e `preco`.[^contrato-lava-jato-controller] [^contrato-categoria-veiculo-controller] (localização: `LavaJatoController` seção Preços por categoria; `CategoriaVeiculoController`)

# Rastreabilidade

* Regido por [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md).
* Envolve as entidades [Customização de Serviço](../entidades/customizacao-servico.md), [Categoria de Veículo](../entidades/categoria-veiculo.md) e [Serviço](../entidades/servico.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-categoria-veiculo-controller]: [Contrato de API - CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md)
