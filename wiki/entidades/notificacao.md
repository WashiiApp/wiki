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
---

# Descrição

Entidade que representa avisos ou mensagens gerenciadas pelo sistema Washii, estritamente vinculadas a um [Agendamento](./agendamento.md) específico e direcionadas do [Cliente](./cliente.md) para o [Lava-jato](./lava-jato.md) ou vice-versa.[^minimundo] (localização: parágrafo 7)

No banco PostgreSQL (tabela `notificacao`), não há acesso para `anon`, e `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`) são restritos estritamente aos usuários envolvidos na transação do agendamento correspondente ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.D)

Dúvidas sobre o disparo automático versus envio manual e ausência de requisitos de leitura constam em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| título | Assunto ou cabeçalho da notificação. | Sim | explicita |
| mensagem | Conteúdo textual da notificação. | Sim | explicita |
| data | Data do envio ou geração da notificação. | Sim | explicita |
| hora | Horário do envio ou geração da notificação. | Sim | explicita |
| status de leitura | Indicador booleano (`true` ou `false`) informando se foi lida. | Sim | explicita |
| remetente | Identificação do perfil originador (`lava-jato` ou `cliente`). | Sim | explicita |

# Relacionamentos

* Um(a) Notificação está estritamente vinculada a [Agendamento](./agendamento.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 7)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
