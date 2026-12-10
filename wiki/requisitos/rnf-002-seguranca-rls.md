---
type: Requisito Não Funcional
codigo: RNF-002
codigo_original: RNF02
title: Proteger acesso a dados com Row Level Security
description: O acesso aos dados no banco deve ser protegido por políticas de segurança a nível de linha (Row Level Security - RLS).
tags: [requisito-nao-funcional, seguranca, banco-de-dados, rls]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O acesso aos dados no banco de dados deve ser protegido por políticas de segurança a nível de linha ([Row Level Security](../glossario/row-level-security.md) - RLS).[^requisitos] (localização: tabela RNF, linha RNF02)

# Critérios de aceitação

* Políticas RLS devem estar habilitadas nas tabelas do banco de dados [PostgreSQL](./rnf-003-banco-postgresql.md) para isolar os registros acessíveis por cada usuário ou estabelecimento.

# Rastreabilidade

* Depende do SGBD especificado em [RNF-003](./rnf-003-banco-postgresql.md).
* Envolve a segurança de acesso às entidades [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [Veículo](../entidades/veiculo.md), [Agendamento](../entidades/agendamento.md) e [Notificação](../entidades/notificacao.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
