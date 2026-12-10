---
type: Entidade
title: Notificação
description: Mensagem ou alerta vinculado a um Agendamento específico e trocado entre Cliente e Lava-jato.
tags: [entidade, notificacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
---

# Descrição

Entidade que representa avisos ou mensagens gerenciadas pelo sistema Washii, estritamente vinculadas a um [Agendamento](./agendamento.md) específico e direcionadas do [Cliente](./cliente.md) para o [Lava-jato](./lava-jato.md) ou vice-versa.[^minimundo] (localização: parágrafo 7)

No banco PostgreSQL (tabela `notificacao`), não há acesso para `anon`, e `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`) são restritos estritamente aos usuários envolvidos na transação do agendamento correspondente ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.D)

Dúvidas sobre o disparo automático versus envio manual e ausência de requisitos de leitura constam em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md). No modelo lógico BRMW, a coluna `titulo` está tipada como `INT` (provável erro tipográfico em vez de texto/`VARCHAR`), conforme registrado em [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).[^diagrama-mer] (localização: Modelo Lógico)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da notificação (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| título | Assunto ou cabeçalho da notificação (`titulo INT` no modelo lógico — provável erro de tipo, ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)). | Sim | explicita |
| mensagem | Conteúdo textual da notificação (`mensagem VARCHAR` no modelo lógico). | Sim | explicita |
| data | Data do envio ou geração da notificação (`data DATE` no modelo lógico). | Sim | explicita |
| hora | Horário do envio ou geração da notificação (`hora TIME` no modelo lógico). | Sim | explicita |
| status de leitura | Indicador booleano (`lida BOOLEAN` no modelo lógico) informando se foi lida. | Sim | explicita |
| remetente | Identificação do perfil originador (`tipo_Remetente` no conceitual; `tipo_remetente VARCHAR` no lógico; `lava-jato` ou `cliente`). | Sim | explicita |

# Relacionamentos

* Um(a) Notificação está estritamente vinculada a [Agendamento](./agendamento.md) (cardinalidade: `1..N` para `1` no modelo conceitual `dispara`; `0..N` para `1` via `id_agendamento` no modelo lógico e no minimundo — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 7; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
