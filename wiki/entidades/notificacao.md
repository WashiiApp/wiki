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
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Descrição

Entidade que representa avisos ou mensagens gerenciadas pelo sistema Washii, estritamente vinculadas a um [Agendamento](./agendamento.md) específico e direcionadas do [Cliente](./cliente.md) para o [Lava-jato](./lava-jato.md) ou vice-versa.[^minimundo] (localização: parágrafo 7)

No banco PostgreSQL (tabela `notificacao`), não há acesso para `anon`, e `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`) são restritos estritamente aos usuários envolvidos na transação do agendamento correspondente ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.D)

Dúvidas sobre o disparo automático versus envio manual e ausência de requisitos de leitura constam em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md). No modelo lógico BRMW, a coluna `titulo` está tipada como `INT` (provável erro tipográfico em vez de texto/`VARCHAR`), conforme registrado em [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).[^diagrama-mer] (localização: Modelo Lógico)

Nos contratos REST (`NotificacaoController`), `NotificacaoResponse` confirma `id` como `UUID`, `agendamentoId`, `titulo` textual, `mensagem`, `data`, `hora`, `lida`, `tipoRemetente` (ex.: `"LAVA_JATO"`) e adiciona `createdAt`.[^contrato-notificacao-controller] (localização: seção Consulta de notificações) A API expõe apenas listagem (`GET /notificacoes/cliente/{clienteId}` e `GET /notificacoes/lava-jato/{lavaJatoId}`) e marcação de leitura (`PATCH /notificacoes/{id}/ler`), sem endpoint `POST` para envio manual; entretanto, deixa essas rotas públicas quando não há token ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).[^contrato-notificacao-controller]

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da notificação (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| título | Assunto ou cabeçalho da notificação (`titulo` textual em `NotificacaoResponse`; `titulo INT` no modelo lógico — erro de tipo, ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^contrato-notificacao-controller] | Sim | explicita |
| mensagem | Conteúdo textual da notificação (`mensagem VARCHAR` no modelo lógico). | Sim | explicita |
| data | Data do envio ou geração da notificação (`data DATE` no modelo lógico). | Sim | explicita |
| hora | Horário do envio ou geração da notificação (`hora TIME` no modelo lógico). | Sim | explicita |
| status de leitura | Indicador booleano (`lida BOOLEAN` no modelo lógico; `lida` em `NotificacaoResponse`) informando se foi lida. | Sim | explicita |
| remetente | Identificação do perfil originador (`tipo_Remetente` no conceitual; `tipo_remetente VARCHAR` no lógico; `tipoRemetente` na API, ex.: `"LAVA_JATO"`). | Sim | explicita |
| createdAt | Timestamp ISO-8601 de criação da notificação em `NotificacaoResponse`.[^contrato-notificacao-controller] (localização: seção Consulta de notificações) | Sim (sistema) | explicita |

# Relacionamentos

* Um(a) Notificação está estritamente vinculada a [Agendamento](./agendamento.md) (cardinalidade: `1..N` para `1` no modelo conceitual `dispara`; `0..N` para `1` via `id_agendamento` no modelo lógico e no minimundo — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 7; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
