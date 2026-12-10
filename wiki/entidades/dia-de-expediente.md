---
type: Entidade
title: Dia de Expediente
description: Registro de funcionamento semanal de um Lava-jato com dia da semana e horários de início e término.
tags: [entidade, expediente, horario]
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
---

# Descrição

Entidade que registra os dias e horários de funcionamento de um [Lava-jato](./lava-jato.md), restringindo os períodos válidos para realização de [Agendamentos](./agendamento.md) conforme [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 3; RN03)

No banco PostgreSQL, corresponde à tabela `disponibilidade` (com apoio da tabela de domínio [Dia da Semana](./dia-da-semana.md): `dias_semana` no conceitual e `seguranca.md`, `dias_semanas` no modelo lógico).[^seguranca] [^diagrama-mer] (localização: segurança Seção 2; Modelo Conceitual e Lógico BRMW) A leitura (`SELECT`) é pública ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para consulta de horários, e a escrita é exclusiva do lava-jato proprietário ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.B) **Contradição registrada:** `seguranca.md` concede apenas `SELECT`, `INSERT` e `UPDATE` no `GRANT` de `disponibilidade`, mas declara política RLS para `INSERT / UPDATE / DELETE` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)).

Questões sobre múltiplos turnos no mesmo dia (ex.: intervalo para almoço) e exceções em feriados estão registradas em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md). Nos contratos REST (`LavaJatoController`), o expediente é gerenciado pelas rotas `POST`, `GET`, `PUT` e `DELETE /lavajatos/{id}/expedientes` (confirmando a operação de exclusão em `disponibilidade` discutida em [PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md) e o uso de `UUID` para `id` e `diaSemanaId`), validando que `horarioTermino` seja posterior a `horarioInicio`.[^contrato-lava-jato-controller] (localização: seção Expediente)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do registro de disponibilidade (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| dia da semana | Referência ao [Dia da Semana](./dia-da-semana.md) de funcionamento (`id_dias_semana FK INT` no modelo lógico).[^diagrama-mer] | Sim | explicita |
| horário de início | Horário de abertura do expediente no dia informado (`hr_inicio TIME` nos diagramas MER).[^diagrama-mer] | Sim | explicita |
| horário de término | Horário de encerramento do expediente no dia informado (`hr_termino TIME` nos diagramas MER).[^diagrama-mer] | Sim | explicita |

# Relacionamentos

* Um(a) Dia de Expediente pertence a [Lava-jato](./lava-jato.md) (cardinalidade: `1..N` para `1` no minimundo e no modelo conceitual `opera`; `0..N` para `1` via `id_lavajato` no modelo lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 3; Modelo Conceitual e Lógico BRMW)
* Um(a) Dia de Expediente referencia um [Dia da Semana](./dia-da-semana.md) (cardinalidade: `1..N` para `1` no modelo conceitual `Rel`; `0..N` para `1` via `id_dias_semana` no modelo lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
