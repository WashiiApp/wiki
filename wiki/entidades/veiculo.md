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
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
---

# Descrição

Entidade que representa cada veículo cadastrado e gerenciado por um [Cliente](./cliente.md), utilizado como alvo único de cada [Agendamento](./agendamento.md).[^minimundo] (localização: parágrafos 4 e 6)

Sua inativação e exclusão são condicionadas à ausência de agendamentos ativos segundo [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md). No banco PostgreSQL (tabela `veiculo`), não há acesso para `anon`, e `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`) são restritos exclusivamente ao cliente titular (`id_cliente = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.C) Os diagramas MER confirmam todos os atributos de [RF-007](../requisitos/rf-007-dados-veiculo.md) (incluindo `marca` e vínculo com [Categoria de Veículo](./categoria-veiculo.md) via `id_categoria_veiculo`), reforçando [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

Nos contratos REST (`ClienteController`), `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` confirma o mecanismo de [soft delete](../glossario/soft-delete.md) marcando o veículo como inativo (`204 No Content`, [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)), e `POST`/`PUT` confirmam `marca`, `modelo`, `cor`, `placa` (única, retornando `409 Conflict` em duplicidade) e `categoria` (informada pelo nome no `VeiculoDTO`).[^contrato-cliente-controller] (localização: seção Veículos) Contudo, `VeiculoDTO` omite `id` e `ativo` na resposta de listagem e busca por placa ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do veículo (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| placa | Identificação da placa do veículo (`placa VARCHAR` no modelo lógico; [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)). | Sim | explicita |
| marca | Fabricante do veículo (`marca VARCHAR` no modelo lógico). | Sim | explicita |
| modelo | Modelo do veículo (`modelo VARCHAR` no modelo lógico). | Sim | explicita |
| cor | Cor do veículo (`cor VARCHAR` no modelo lógico). | Sim | explicita |
| categoria | Referência à [Categoria de Veículo](./categoria-veiculo.md) (`id_categoria_veiculo FK INT` no modelo lógico): `moto`, `carro`, `pickup`, `caminhão`, `van` ou `SUV`.[^diagrama-mer] | Sim | explicita |
| status ativo | Indicador booleano (`ativo BOOLEAN` no modelo lógico) de disponibilidade do veículo para agendamentos ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Veículo pertence a [Cliente](./cliente.md) (cardinalidade: `1..N` para `1` no minimundo e no modelo conceitual `possui`; `0..N` para `1` via `id_cliente` no modelo lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 4; Modelo Conceitual e Lógico BRMW)
* Um(a) Veículo pertence a uma [Categoria de Veículo](./categoria-veiculo.md) (cardinalidade: `0..N` para `1` nos diagramas MER).[^diagrama-mer] (localização: relacionamento `tem` no Modelo Conceitual; `id_categoria_veiculo` no Modelo Lógico)
* Um(a) Veículo é associado a [Agendamento](./agendamento.md) (cardinalidade: `1` para `0..N` nos diagramas MER).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 6; relacionamento `faz` no Modelo Conceitual e ligação no Modelo Lógico)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
