---
type: Entidade
title: Dia da Semana
description: Tabela de domínio que enumera os dias da semana associados ao expediente dos lava-jatos.
tags: [entidade, dominio, expediente, calendario]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

Entidade de domínio que representa os dias da semana (segunda a domingo) utilizados na definição dos [Dias de Expediente](./dia-de-expediente.md) (`disponibilidade`) de um [Lava-jato](./lava-jato.md).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 3; Modelo Conceitual e Modelo Lógico BRMW)

No banco PostgreSQL, o documento de segurança e o modelo conceitual nomeiam a tabela como `dias_semana` (leitura pública `SELECT` para `anon` e `authenticated`, [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)),[^seguranca] (localização: Seção 2, subseções ANON e AUTHENTICATED item 1) enquanto o modelo lógico a grafa no plural como `dias_semanas` (divergência registrada em [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] (localização: Modelo Lógico) Nos contratos REST (`LavaJatoController`), `ExpedienteRequest` exige `diaSemanaId` como `UUID` e `ExpedienteResponse` devolve `diaSemanaId` e `diaSemana` (ex.: `"Segunda-feira"`), porém não há endpoint dedicado para listar os dias da semana ([PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md)).[^contrato-lava-jato-controller] (localização: seção Expediente)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do dia da semana (`PK INT` no modelo lógico; `UUID` em `diaSemanaId` nos contratos de expediente).[^diagrama-mer] [^contrato-lava-jato-controller] (localização: Modelo Conceitual e Lógico; `LavaJatoController` seção Expediente) | Sim | explicita |
| nome | Nome completo do dia da semana (`VARCHAR` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| nome_curto | Abreviação ou sigla do dia da semana (`VARCHAR` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |

# Relacionamentos

* Um(a) Dia da Semana referencia registros de [Dia de Expediente](./dia-de-expediente.md) (`disponibilidade`) (cardinalidade: `1` para `1..N` no modelo conceitual e `1` para `0..N` no modelo lógico, registrado em [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^diagrama-mer] (localização: relacionamento `Rel` no Modelo Conceitual; ligação `dias_semanas`–`disponibilidade` no Modelo Lógico)

[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
