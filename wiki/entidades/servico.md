---
type: Entidade
title: Serviço
description: Serviço oferecido por um Lava-jato, com preço e duração customizados por categoria de veículo.
tags: [entidade, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Descrição

Entidade que representa um serviço oferecido por um [Lava-jato](./lava-jato.md), como lavagem, polimento ou higienização, com valores e tempos configurados por categoria de veículo.[^minimundo] (localização: parágrafo 5)

Sobre a lista completa de categorias de serviço ("etc."), consulte [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md). Sobre bloqueio de serviços inativos em agendamentos, consulte [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| nome | Título identificador do serviço. | Sim | explicita |
| descrição | Detalhamento do que o serviço compreende. | Sim | explicita |
| status ativo | Indicador booleano (`true` ou `false`) de ativação do serviço. | Sim | explicita |
| categoria | [Categoria de serviço](../glossario/categoria-de-servico.md) (lavagem, polimento, higienização e outras a definir). | Sim | explicita |

# Relacionamentos

* Um(a) Serviço é oferecido por [Lava-jato](./lava-jato.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 5)
* Um(a) Serviço possui [Customização de Serviço](./customizacao-servico.md) por categoria de veículo (cardinalidade: 1 para 1..N).[^minimundo] (localização: parágrafo 5)
* Um(a) Serviço compõe [Agendamento](./agendamento.md) (cardinalidade: N para M, sendo ao menos 1 serviço por agendamento).[^minimundo] (localização: parágrafo 6)
* Um(a) Serviço recebe [Avaliação](./avaliacao.md) de clientes (cardinalidade: 1 para 0..N).[^minimundo] (localização: parágrafo 5)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
