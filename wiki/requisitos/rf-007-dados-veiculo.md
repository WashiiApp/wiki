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
---

# Descrição

O sistema deve armazenar para cada [Veículo](../entidades/veiculo.md) os atributos placa, marca, modelo, cor, [categoria de veículo](../glossario/categoria-de-veiculo.md) (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`) e status ativo (`true`/`false`).[^requisitos] [^minimundo] (localização: tabela RF, linha RF07; minimundo parágrafo 4)

# Critérios de aceitação

* A categoria informada deve pertencer à lista prevista (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`).
* Dúvidas sobre formato e unicidade de placa constam em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Rastreabilidade

* Complementa [RF-006](./rf-006-gerenciamento-veiculos-cliente.md) e é restrito por [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) quanto ao uso do status ativo.
* Envolve a entidade [Veículo](../entidades/veiculo.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
