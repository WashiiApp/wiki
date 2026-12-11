---
type: Fonte
title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP)
description: Relato técnico da implementação de bloqueio otimista com JPA @Version, retentativas via Spring Resilience e HTTP 409 Conflict nas mudanças de status de agendamentos.
categoria: outro
arquivo_original: raw/acid_cap.md
tags: [fonte, concorrencia, acid, cap, optimistic-locking, jpa, spring-boot, redis]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/acid_cap.md) (Laboratório 6 - ACIDE, CAP; data `04/11/2026`; responsável Eduardo Ferreira da Cunha Melo; repositório `https://github.com/WashiiApp/api`).

# Resumo

O documento descreve a implementação de [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) sobre alterações concorrentes de status da entidade [Agendamento](../entidades/agendamento.md) na API em [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md):

* **Versionamento da entidade:** inclusão da propriedade `versao` mapeada com `@Version` (JPA/Hibernate) na coluna correspondente no [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md), impedindo sobrescritas silenciosas em atualizações concorrentes na mesma linha.[^acid-cap]
* **Operações protegidas e retentativa:** aplicação nos métodos `cancelarPeloCliente` ([RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md)) e `atualizarStatus` ([RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md)) em `AgendamentoService`, com `@Retryable` (habilitado por `ResilienceConfig` com `@EnableResilientMethods`) realizando até duas novas tentativas apenas para conflitos de versão, reavaliando as regras de transição em cada tentativa.
* **Tratamento de conflitos e cache:** `GlobalExceptionHandler` retorna HTTP `409 Conflict` para conflitos de bloqueio otimista e transições inválidas; ambas as operações também invalidam o cache de horários disponíveis no Redis ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)).
* **Limitação explícita:** o mecanismo protege alterações concorrentes na **mesma linha** de agendamento, mas **não impede** por si só que duas novas reservas em linhas diferentes ultrapassem a capacidade simultânea ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).

# Páginas criadas ou enriquecidas

* **Requisitos Não Funcionais:** [RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md), [RNF-001](../requisitos/rnf-001-backend-spring-boot.md), [RNF-003](../requisitos/rnf-003-banco-postgresql.md), [RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md).
* **Requisitos Funcionais e Regras:** [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md), [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
* **Entidades:** [Agendamento](../entidades/agendamento.md).
* **Glossário e Decisões:** [Controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md), [DEC-002](../decisoes/dec-002-bloqueio-otimista-versao-agendamento.md).
* **Pendências e Sínteses:** [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md), [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md), [Arquitetura de Cache](../sinteses/arquitetura-cache.md), [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
