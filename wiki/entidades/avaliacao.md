---
type: Entidade
title: Avaliação
description: Feedback publicado por um Cliente autenticado sobre um Serviço realizado em um Agendamento concluído.
tags: [entidade, avaliacao, feedback]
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

Entidade que registra a opinião de um [Cliente](./cliente.md) sobre um [Serviço](./servico.md) prestado, condicionada à existência de um [Agendamento](./agendamento.md) com status `concluído` e sem duplicidade por atendimento ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 5; RN07)

A escala de `nível de satisfação` está em aberto em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| nível de satisfação | Nota ou grau de satisfação atribuído pelo cliente ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)). | Sim | explicita |
| data de publicação | Data em que a avaliação foi registrada. | Sim | explicita |
| comentário | Texto livre opcional com observações do cliente. | Não | explicita |

# Relacionamentos

* Um(a) Avaliação é publicada por [Cliente](./cliente.md) (cardinalidade: N para 1).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 5; RN07)
* Um(a) Avaliação refere-se a [Serviço](./servico.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 5)
* Um(a) Avaliação vincula-se a um [Agendamento](./agendamento.md) concluído para controle de não duplicidade (cardinalidade: N para 1, com unicidade por par agendamento-serviço).[^regras-de-negocio] (localização: RN07)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
