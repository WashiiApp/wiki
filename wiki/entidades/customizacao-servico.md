---
type: Entidade
title: Customização de Serviço
description: Registro de preço e duração de um Serviço para uma categoria específica de veículo.
tags: [entidade, servico, customizacao, preco, duracao]
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Descrição

Entidade modelada com `origem: derivada` para reificar o registro de preço e duração de um [Serviço](./servico.md) para cada [categoria de veículo](../glossario/categoria-de-veiculo.md) atendida. O minimundo afirma que "o preço e a duração do serviço são customizados por uma ou mais categorias de veículo",[^minimundo] (localização: parágrafo 5) e [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) refere-se explicitamente a esse "registro de preço/duração para determinada categoria".[^regras-de-negocio] (localização: RN02)

A ausência desse registro indica que o serviço não atende à respectiva categoria de veículo, bloqueando sua seleção no agendamento ([RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).[^requisitos] [^regras-de-negocio] (localização: tabela RF, linha RF09; RN02)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| categoria do veículo | [Categoria de veículo](../glossario/categoria-de-veiculo.md) contemplada (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`). | Sim | explicita |
| preço | Valor cobrado pelo serviço para essa categoria de veículo. | Sim | explicita |
| duração | Tempo estimado de execução do serviço para essa categoria de veículo. | Sim | explicita |

# Relacionamentos

* Um(a) Customização de Serviço pertence a [Serviço](./servico.md) (cardinalidade: 1..N para 1; combinação única de serviço e categoria do veículo).[^minimundo] (localização: parágrafo 5)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
