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
---

# Descrição

Entidade que registra os dias e horários de funcionamento de um [Lava-jato](./lava-jato.md), restringindo os períodos válidos para realização de [Agendamentos](./agendamento.md) conforme [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 3; RN03)

No banco PostgreSQL, corresponde à tabela `disponibilidade` (com apoio da tabela de domínio estática `dias_semana`). A leitura (`SELECT`) é pública ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para consulta de horários, e a escrita é exclusiva do lava-jato proprietário ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.B) **Contradição registrada:** `seguranca.md` concede apenas `SELECT`, `INSERT` e `UPDATE` no `GRANT` de `disponibilidade`, mas declara política RLS para `INSERT / UPDATE / DELETE` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)).

Questões sobre múltiplos turnos no mesmo dia (ex.: intervalo para almoço) e exceções em feriados estão registradas em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| dia da semana | Dia da semana de funcionamento (segunda a domingo). | Sim | explicita |
| horário de início | Horário de abertura do expediente no dia informado. | Sim | explicita |
| horário de término | Horário de encerramento do expediente no dia informado. | Sim | explicita |

# Relacionamentos

* Um(a) Dia de Expediente pertence a [Lava-jato](./lava-jato.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 3)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
