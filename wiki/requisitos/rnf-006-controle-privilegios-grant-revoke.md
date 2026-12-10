---
type: Requisito Não Funcional
codigo: RNF-006
title: Controlar privilégios de acesso por objeto via GRANT e REVOKE
description: O banco de dados PostgreSQL deve aplicar controle de privilégios por objeto via GRANT e REVOKE segundo o Princípio do Menor Privilégio para os papéis anon e authenticated.
tags: [requisito-nao-funcional, seguranca, banco-de-dados, grant, revoke, postgresql]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

O sistema deve aplicar controle de acesso por objeto no banco de dados [PostgreSQL](./rnf-003-banco-postgresql.md) por meio de comandos `GRANT` e `REVOKE`, seguindo o [Princípio do Menor Privilégio](../glossario/principio-do-menor-privilegio.md), de modo a definir quais papéis (`anon` e `authenticated`) podem executar operações em cada tabela antes mesmo da execução das consultas.[^seguranca] (localização: introdução e Seções 1 e 2)

# Critérios de aceitação

* O papel `anon` ([Visitante](../atores/visitante.md)) deve ter permissão exclusiva de `SELECT` nas tabelas de vitrine e catálogo público (`lava_jato`, `servico` ativos, `categoria_servico`, `categoria_veiculo`, `dias_semana`, `disponibilidade`, `categoria_veiculo_servico` e `avaliacao`), com acesso revogado (`REVOKE ALL`) às demais tabelas.[^seguranca] (localização: Seção 2, subseção ANON e tabela RESUMO)
* O papel `authenticated` ([Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md)) deve possuir apenas `SELECT` nas tabelas de domínio (`categoria_servico`, `categoria_veiculo`, `dias_semana`), `SELECT`/`INSERT`/`UPDATE` nas tabelas transacionais e de perfil (`usuario`, `cliente`, `lava_jato`, `servico`, `disponibilidade`, `veiculo`, `agendamento`, `notificacao`) e `SELECT`/`INSERT`/`UPDATE`/`DELETE` em `agendamento_servico`, `telefone`, `usuario_telefone`, `avaliacao` e `categoria_veiculo_servico`.[^seguranca] (localização: Seção 2, subseção AUTHENTICATED e tabela RESUMO)
* **Contradições em aberto:** Divergência sobre `DELETE` na tabela `disponibilidade` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)) e conflito entre [Hard delete](../glossario/hard-delete.md) e [RNF-005](./rnf-005-soft-delete.md) ([PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).

# Rastreabilidade

* Regido por [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Opera em conjunto com [RNF-002](./rnf-002-seguranca-rls.md), [RNF-003](./rnf-003-banco-postgresql.md) e [RNF-007](./rnf-007-autenticacao-supabase-auth.md).
* Detalhado na síntese [Arquitetura de Segurança e Controle de Acesso](../sinteses/arquitetura-seguranca.md).
* Envolve os atores [Visitante](../atores/visitante.md), [Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md) e todas as entidades persistidas no banco.

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
