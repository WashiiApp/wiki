---
type: Termo
title: Controle de concorrência otimista
description: Estratégia de controle de concorrência que detecta alterações simultâneas por meio de um campo de versão do registro no momento da gravação.
tags: [glossario, concorrencia, banco-de-dados, jpa]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Definição

Técnica de controle de concorrência (também chamada de *optimistic locking*) em que cada registro possui um atributo de versão (`versao`, gerenciado via `@Version` no JPA/Hibernate) verificado e incrementado no momento da persistência no banco de dados.[^acid-cap] (localização: Resumo e Atividades realizadas)

Quando duas transações leem a mesma versão de um registro e tentam atualizá-lo simultaneamente, a primeira gravação válida incrementa a versão e a segunda é rejeitada por detectar versão desatualizada, podendo ser repetida automaticamente ou recusada com HTTP `409 Conflict`.[^acid-cap] (localização: Resumo e Resultado)

# Sinônimos e usos no projeto

* **Bloqueio otimista**: termo equivalente utilizado na fonte técnica de laboratório para descrever a proteção de alterações concorrentes de status em [Agendamento](../entidades/agendamento.md) ([RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md)).

[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
