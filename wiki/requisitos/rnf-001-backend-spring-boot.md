---
type: Requisito Não Funcional
codigo: RNF-001
codigo_original: RNF01
title: Implementar backend em Spring Boot
description: O sistema backend deve ser desenvolvido utilizando o framework Spring Boot.
tags: [requisito-nao-funcional, arquitetura, backend, spring-boot]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema backend do Washii deve ser desenvolvido em Spring Boot.[^requisitos] (localização: tabela RNF, linha RNF01)

# Critérios de aceitação

* A camada de backend e APIs do sistema deve adotar o ecossistema Spring Boot.

# Rastreabilidade

* Integra-se à persistência definida em [RNF-003](./rnf-003-banco-postgresql.md) e à operação online descrita em [RNF-004](./rnf-004-comunicacao-tempo-real.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
