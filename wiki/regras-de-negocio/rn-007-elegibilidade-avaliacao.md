---
type: Regra de Negócio
codigo: RN-007
codigo_original: RN07
title: Elegibilidade para Avaliação
description: Restringe o envio de avaliação a clientes autenticados com agendamento concluído do serviço e veda duplicidade por atendimento.
tags: [regra-de-negocio, avaliacao, agendamento, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Regra

Quando um [Cliente](../atores/cliente.md) tentar enviar uma [Avaliação](../entidades/avaliacao.md) para um [Serviço](../entidades/servico.md), então o sistema deve permitir o envio somente se o cliente estiver autenticado, possuir um [Agendamento](../entidades/agendamento.md) com status `concluído` que contenha aquele serviço e ainda não tiver registrado feedback para o mesmo atendimento.[^regras-de-negocio] [^minimundo] (localização: RN07; minimundo parágrafo 5)

Na camada de banco de dados, a leitura (`SELECT`) de `avaliacao` é pública, enquanto `INSERT`, `UPDATE` e `DELETE` são restritos exclusivamente ao cliente que realizou o atendimento e é o criador do registro.[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.F)

# Exceções

* **Lacuna relacionada:** Embora exija cliente autenticado, não há requisito funcional específico de login/autenticação listado em `requisitos.md` ([PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md)).
* **Contradição relacionada:** A permissão de [Hard delete](../glossario/hard-delete.md) (`DELETE`) e edição (`UPDATE`) em `avaliacao` prevista em `seguranca.md` conflita com [RNF-005](../requisitos/rnf-005-soft-delete.md) e levanta a dúvida se a exclusão física permitiria reenviar avaliação para o mesmo atendimento ([PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).

# Entidades afetadas

* [Avaliação](../entidades/avaliacao.md) — restringe criação por elegibilidade e impede duplicidade por atendimento.
* [Agendamento](../entidades/agendamento.md) — comprova realização com status `concluído`.
* [Serviço](../entidades/servico.md) — alvo da avaliação.
* [Cliente](../entidades/cliente.md) — autor autenticado da avaliação.

# Rastreabilidade

* Rege [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md) e relaciona-se com [RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md), [RN-008](./rn-008-acesso-publico-vitrine-catalogo.md) e [RN-009](./rn-009-isolamento-dados-privados-titularidade.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
