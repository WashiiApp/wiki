---
type: Decisão
codigo: DEC-002
title: Adoção de bloqueio otimista (@Version) com retentativa para status de agendamento
description: Registro da decisão técnica de proteger mudanças concorrentes de status em Agendamento via controle de concorrência otimista, @Retryable e resposta 409 Conflict.
tags: [decisao, arquitetura, concorrencia, agendamento, spring-boot]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Contexto

Operações simultâneas sobre o mesmo [Agendamento](../entidades/agendamento.md) (como cancelamento pelo [Cliente](../atores/cliente.md) em [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md) e conclusão pelo [Lava-jato](../atores/lava-jato.md) em [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md)) podem ler o registro ainda em `AGENDADO` e causar sobrescrita silenciosa de estado sem detecção de conflito.[^acid-cap] (localização: Resumo e Atividades realizadas, item 1)

# Decisão

Adotar [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) na entidade [Agendamento](../entidades/agendamento.md) (aguardando validação humana em `verified` para promoção a `stable`):[^acid-cap] (localização: Resumo, Atividades realizadas e Resultado)

1. Adicionar a propriedade `versao` com `@Version` (JPA/Hibernate) mapeada no [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md).
2. Proteger `cancelarPeloCliente` e `atualizarStatus` (`AgendamentoService`) com `@Retryable` (habilitado por `ResilienceConfig` via `@EnableResilientMethods`) permitindo até duas novas tentativas apenas para conflitos de versão, relendo o estado atualizado e reavaliando as regras de transição ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)).
3. Responder com HTTP `409 Conflict` via `GlobalExceptionHandler` quando persistir conflito de versão ou quando a transição não for mais permitida.
4. Invalidar o cache de horários disponíveis no Redis (`HorarioDisponivelRedisService`) nessas alterações de status.

# Alternativas consideradas

* Atualizações sem controle de versão (descartada por permitir sobrescrita silenciosa entre transações concorrentes).[^acid-cap] (localização: Atividades realizadas, item 1)
* Estratégias adicionais de coordenação para criação simultânea de novas reservas em linhas distintas ainda permanecem pendentes em [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md).[^acid-cap] (localização: Resultado, parágrafo 2)

# Responsável e data

* Eduardo Ferreira da Cunha Melo — Laboratório 6 (`04/11/2026`), documentado em [Controle de Concorrência Otimista em Agendamentos](../fontes/acid-cap.md) (pendente de confirmação `human:` para promoção e resolução de [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).

# Rastreabilidade

* Origina [RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md) e atualiza [Agendamento](../entidades/agendamento.md).

[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
