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
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Descrição

Entidade que representa um serviço oferecido por um [Lava-jato](./lava-jato.md), como lavagem, polimento ou higienização, com valores e tempos configurados por categoria de veículo.[^minimundo] (localização: parágrafo 5)

No banco PostgreSQL (tabela `servico`), a leitura (`SELECT`) pública é permitida apenas para serviços ativos (`ativo = true`, [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)), enquanto `INSERT` e `UPDATE` são restritos ao lava-jato proprietário do catálogo ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, subseção ANON e tabela RESUMO; Seção 3.B) Sobre a visibilidade de serviços inativos (`ativo = false`) para o próprio lava-jato e no histórico de agendamentos, consulte [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md).

Sobre a lista completa de categorias de serviço ("etc."), consulte [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md). Sobre bloqueio de serviços inativos em agendamentos, consulte [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md). Os diagramas MER confirmam a presença de `descricao` e a normalização da categoria por meio da tabela [Categoria de Serviço](./categoria-servico.md) (`id_categoria_servico FK INT`).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

Nos contratos REST (`LavaJatoController` e `AgendamentoController`), confirmam-se `id` como `UUID`, `descricao` no payload de criação/edição, unicidade do nome do serviço dentro do mesmo lava-jato (`409 Conflict` em `PUT`), e bloqueio de serviços inativos (`ativo = false`) tanto na consulta de horários disponíveis (`404 Not Found`) quanto na criação de agendamentos (`400 Bad Request`).[^contrato-lava-jato-controller] [^contrato-agendamento-controller] (localização: `LavaJatoController` seções Serviços e Horários disponíveis; `AgendamentoController` `POST /agendamentos`) Contudo, `POST .../servicos` cria o serviço sem customizações iniciais de preço ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)), `DELETE .../servicos/{servicoId}` coexiste com `PATCH .../status` sem explicitar soft vs. hard delete ([PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)), e `PATCH .../status` retorna `500` quando o token está ausente ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do serviço (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| nome | Título identificador do serviço (`nome VARCHAR` no modelo lógico). | Sim | explicita |
| descrição | Detalhamento do que o serviço compreende (`descricao VARCHAR` no modelo lógico; ver [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)). | Sim | explicita |
| status ativo | Indicador booleano (`ativo BOOLEAN` no modelo lógico) de ativação do serviço. | Sim | explicita |
| categoria | Referência à [Categoria de Serviço](./categoria-servico.md) (`id_categoria_servico FK INT` no modelo lógico; lavagem, polimento, higienização e outras a definir).[^diagrama-mer] | Sim | explicita |

# Relacionamentos

* Um(a) Serviço é oferecido por [Lava-jato](./lava-jato.md) (cardinalidade: `0..N` para `1` via `id_lavajato` nos diagramas MER; `1..N` por lava-jato no minimundo — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)
* Um(a) Serviço pertence a uma [Categoria de Serviço](./categoria-servico.md) (cardinalidade: `0..N` para `1` nos diagramas MER).[^diagrama-mer] (localização: relacionamento `tem` no Modelo Conceitual; `id_categoria_servico` no Modelo Lógico)
* Um(a) Serviço possui [Customização de Serviço](./customizacao-servico.md) (`categoria_veiculo_servico`) por categoria de veículo (cardinalidade: `1` para `0..N` nos diagramas MER, em contraste com mínimo 1 categoria em [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)
* Um(a) Serviço compõe [Agendamento](./agendamento.md) via `agendamento_servico` (cardinalidade: `1..N` no conceitual; `0..N` via `agendamento_servico` no lógico).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 6; Modelo Conceitual e Lógico BRMW)
* Um(a) Serviço recebe [Avaliação](./avaliacao.md) de clientes (cardinalidade: `1` para `0..N` no modelo lógico e `0..N` no conceitual).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
