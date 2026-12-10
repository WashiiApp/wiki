---
type: Termo
title: Cache Aside
description: Padrão de cache sob demanda em que a aplicação consulta o cache antes do banco e atualiza ou invalida entradas em eventos de leitura e escrita.
tags: [glossario, arquitetura, cache, performance]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
---

# Definição

Estratégia de gerenciamento de cache adotada no Washii ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)) em que a camada de aplicação lê os dados primeiro do cache (Redis ou Caffeine) e, em caso de ausência ou indisponibilidade ([RNF-009](../requisitos/rnf-009-tolerancia-falhas-fallback-cache.md)), consulta o banco relacional [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md), mantendo a consistência por [TTL](../glossario/ttl.md) e invalidação imediata em eventos de mutação.[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, itens 2 e 3)

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
