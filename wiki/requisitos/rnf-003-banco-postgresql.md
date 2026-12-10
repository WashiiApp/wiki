---
type: Requisito Não Funcional
codigo: RNF-003
codigo_original: RNF03
title: Utilizar banco de dados PostgreSQL
description: O sistema deve utilizar um banco de dados relacional PostgreSQL.
tags: [requisito-nao-funcional, banco-de-dados, postgresql]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve utilizar um banco de dados relacional PostgreSQL.[^requisitos] (localização: tabela RNF, linha RNF03)

# Critérios de aceitação

* Toda a persistência relacional e recursos como [RLS](./rnf-002-seguranca-rls.md) e [soft delete](./rnf-005-soft-delete.md) devem ser implementados sobre PostgreSQL.

# Rastreabilidade

* Suporta [RNF-001](./rnf-001-backend-spring-boot.md), [RNF-002](./rnf-002-seguranca-rls.md) e [RNF-005](./rnf-005-soft-delete.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
