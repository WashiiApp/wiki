---
type: Requisito Funcional
codigo: RF-007
codigo_original: RF07
title: Registrar dados e categoria do veículo
description: Cada veículo deve conter placa, marca, modelo, cor, categoria e status ativo.
tags: [requisito-funcional, veiculo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Descrição

O sistema deve armazenar para cada [Veículo](../entidades/veiculo.md) os atributos placa, marca, modelo, cor, [categoria de veículo](../glossario/categoria-de-veiculo.md) (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`) e status ativo (`true`/`false`).[^requisitos] [^minimundo] (localização: tabela RF, linha RF07; minimundo parágrafo 4)

# Critérios de aceitação

* A categoria informada deve pertencer à lista prevista (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`), consultável via `GET /categorias-veiculos`.[^contrato-categoria-veiculo-controller]
* No contrato `ClienteController`, `VeiculoDTO` exige `placa`, `marca`, `modelo`, `cor` e `categoria` (pelo nome, retornando `409 Conflict` em placa duplicada), porém omite `id` e `ativo` na resposta ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-cliente-controller] (localização: seção Veículos)
* Dúvidas sobre formato e unicidade de placa constam em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Rastreabilidade

* Complementa [RF-006](./rf-006-gerenciamento-veiculos-cliente.md) e é restrito por [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) quanto ao uso do status ativo.
* Envolve as entidades [Veículo](../entidades/veiculo.md) e [Categoria de Veículo](../entidades/categoria-veiculo.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-categoria-veiculo-controller]: [Contrato de API - CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md)
