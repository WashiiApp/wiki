---
type: Entidade
title: Veículo
description: Automóvel ou motocicleta gerenciado por um Cliente e associado a agendamentos.
tags: [entidade, veiculo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

Entidade que representa cada veículo cadastrado e gerenciado por um [Cliente](./cliente.md), utilizado como alvo único de cada [Agendamento](./agendamento.md).[^minimundo] (localização: parágrafos 4 e 6)

Sua inativação e exclusão são condicionadas à ausência de agendamentos ativos segundo [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md). No banco PostgreSQL (tabela `veiculo`), não há acesso para `anon`, e `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`) são restritos exclusivamente ao cliente titular (`id_cliente = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.C)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| placa | Identificação da placa do veículo ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)). | Sim | explicita |
| marca | Fabricante do veículo. | Sim | explicita |
| modelo | Modelo do veículo. | Sim | explicita |
| cor | Cor do veículo. | Sim | explicita |
| categoria | [Categoria de veículo](../glossario/categoria-de-veiculo.md): `moto`, `carro`, `pickup`, `caminhão`, `van` ou `SUV`. | Sim | explicita |
| status ativo | Indicador booleano (`true` ou `false`) de disponibilidade do veículo para agendamentos ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Veículo pertence a [Cliente](./cliente.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 4)
* Um(a) Veículo é associado a [Agendamento](./agendamento.md) (cardinalidade: 1 para 0..N).[^minimundo] (localização: parágrafo 6)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
