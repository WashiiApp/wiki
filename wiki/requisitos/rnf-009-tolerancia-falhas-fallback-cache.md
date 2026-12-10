---
type: Requisito Não Funcional
codigo: RNF-009
title: Garantir tolerância a falhas do cache com fallback automático ao banco
description: A indisponibilidade temporária do Redis não deve impactar o funcionamento da aplicação, executando fallback transparente para o PostgreSQL.
tags: [requisito-nao-funcional, resiliencia, tolerancia-a-falhas, cache, redis]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
---

# Descrição

A infraestrutura de cache distribuído implementada pela classe base `BaseRedisCacheService` deve tratar falhas de comunicação ou indisponibilidade temporária do **Redis** de forma transparente, realizando **fallback automático** para o banco de dados [PostgreSQL](./rnf-003-banco-postgresql.md) sem interromper as requisições da aplicação.[^estrategia-cache-aside] (localização: Atividades realizadas, item 2; Resultado, item 5)

# Critérios de aceitação

* Caso o servidor Redis esteja indisponível durante uma leitura, escrita ou invalidação em cache, `BaseRedisCacheService` deve capturar a falha e redirecionar a consulta diretamente para a base relacional [PostgreSQL](./rnf-003-banco-postgresql.md).[^estrategia-cache-aside] (localização: Atividades realizadas, item 2; Resultado, item 5)
* A operação das rotinas de negócio (consulta de estabelecimentos, catálogo de serviços, expediente e horários disponíveis) deve permanecer funcional mesmo com o Redis fora do ar.

# Rastreabilidade

* Complementa [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md) e conecta-se a [RNF-001](./rnf-001-backend-spring-boot.md) e [RNF-003](./rnf-003-banco-postgresql.md).
* Resguarda a disponibilidade operacional dos fluxos de [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) e [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md).
* Documentado em [Arquitetura de Cache](../sinteses/arquitetura-cache.md).

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
