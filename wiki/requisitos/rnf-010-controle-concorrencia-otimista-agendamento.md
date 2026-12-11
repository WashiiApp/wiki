---
type: Requisito Não Funcional
codigo: RNF-010
title: Controlar concorrência otimista nas alterações de status de agendamento
description: O backend deve aplicar controle de concorrência otimista via @Version, retentativas automáticas para conflito de versão e HTTP 409 Conflict nas mudanças de status de agendamentos.
tags: [requisito-nao-funcional, concorrencia, optimistic-locking, agendamento, spring-boot]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Descrição

O backend em [Spring Boot](./rnf-001-backend-spring-boot.md) deve implementar [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) nas alterações de status da entidade [Agendamento](../entidades/agendamento.md), evitando sobrescrita silenciosa quando múltiplas transações tentam modificar o mesmo registro simultaneamente.[^acid-cap] (localização: Resumo e Atividades realizadas)

# Critérios de aceitação

* A entidade [Agendamento](../entidades/agendamento.md) deve possuir o atributo `versao` anotado com `@Version` (JPA/Hibernate) mapeado no [PostgreSQL](./rnf-003-banco-postgresql.md), rejeitando gravações com versão desatualizada.[^acid-cap] (localização: Atividades realizadas, item 2)
* Os métodos `cancelarPeloCliente` ([RF-014](./rf-014-cancelamento-agendamento-cliente.md)) e `atualizarStatus` ([RF-015](./rf-015-alteracao-status-agendamento-lava-jato.md)) de `AgendamentoService` devem ser protegidos com `@Retryable` (habilitado via `ResilienceConfig` com `@EnableResilientMethods`), executando até duas novas tentativas após a inicial exclusivamente para conflitos de bloqueio otimista e reavaliando as regras de [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) sobre o estado relido.[^acid-cap] (localização: Atividades realizadas, itens 3 a 5)
* O `GlobalExceptionHandler` deve responder com status HTTP `409 Conflict` quando persistir conflito de bloqueio otimista ou quando a transição concorrente tiver se tornado inválida pela regra de negócio.[^acid-cap] (localização: Atividades realizadas, item 6)
* As alterações de status protegidas devem invalidar o cache de horários disponíveis do [Lava-jato](../entidades/lava-jato.md) na data do agendamento no Redis ([RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md)).[^acid-cap] (localização: Atividades realizadas, item 8)
* **Limitação e pendência:** Esse controle protege atualizações concorrentes na mesma linha de agendamento, mas não impede que duas novas reservas em linhas distintas ultrapassem a capacidade simultânea ([RF-013](./rf-013-validacao-capacidade-simultanea.md), [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).[^acid-cap] (localização: Resultado, parágrafo 2)

# Rastreabilidade

* Suporta [RF-014](./rf-014-cancelamento-agendamento-cliente.md), [RF-015](./rf-015-alteracao-status-agendamento-lava-jato.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md).
* Envolve [Agendamento](../entidades/agendamento.md), [RNF-001](./rnf-001-backend-spring-boot.md), [RNF-003](./rnf-003-banco-postgresql.md) e [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md).
* Documentado em [DEC-002](../decisoes/dec-002-bloqueio-otimista-versao-agendamento.md).

[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
