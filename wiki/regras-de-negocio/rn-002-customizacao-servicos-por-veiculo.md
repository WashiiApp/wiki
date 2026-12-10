---
type: Regra de Negócio
codigo: RN-002
codigo_original: RN02
title: Customização de Serviços por Veículo
description: Bloqueia a seleção de um serviço cujo preço e duração não estejam customizados para a categoria do veículo escolhido.
tags: [regra-de-negocio, servico, veiculo, precificacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Regra

Se um [Lava-jato](../entidades/lava-jato.md) não possuir um registro de [Customização de Serviço](../entidades/customizacao-servico.md) (preço e duração) para a [categoria de veículo](../glossario/categoria-de-veiculo.md) correspondente ao [Veículo](../entidades/veiculo.md) selecionado, então o sistema deve bloquear a seleção daquele [Serviço](../entidades/servico.md) no agendamento.[^regras-de-negocio] [^minimundo] (localização: RN02; minimundo parágrafo 5)

# Exceções

* Nenhuma exceção explícita nas fontes.

# Entidades afetadas

* [Serviço](../entidades/servico.md) — restringe a disponibilidade do serviço conforme a categoria do veículo.
* [Customização de Serviço](../entidades/customizacao-servico.md) — armazena os valores de preço e duração por categoria.
* [Veículo](../entidades/veiculo.md) — determina a categoria utilizada na validação.
* [Agendamento](../entidades/agendamento.md) — tem seleção de serviços limitada e cálculos baseados na customização.

# Rastreabilidade

* Rege [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md) e [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
