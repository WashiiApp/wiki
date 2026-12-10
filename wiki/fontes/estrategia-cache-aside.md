---
type: Fonte
title: Estratégia de Cache Aside do sistema Washii
description: Relato técnico da implementação híbrida de Cache Aside com Redis, Caffeine, serialização Jackson 3 e fallback automático ao banco de dados.
categoria: outro
arquivo_original: raw/estrategia-cache-aside.md
tags: [fonte, arquitetura, cache, redis, caffeine, performance]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/estrategia-cache-aside.md).

# Resumo

O documento descreve o desenvolvimento e a aplicação da estratégia de [Cache Aside](../glossario/cache-aside.md) no backend do sistema Washii, visando otimizar a performance de leitura e proteger o banco relacional [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md):

* **Classificação operacional das entidades:** mapeia o domínio em quadrantes de leitura e escrita, separando entidades de alta leitura e baixa escrita ([Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Categoria de Veículo](../entidades/categoria-veiculo.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Dia da Semana](../entidades/dia-da-semana.md)), dados dinâmicos de alta leitura e alta escrita (horários disponíveis) e entidades de baixa leitura e baixa escrita fora do cache ([Avaliação](../entidades/avaliacao.md), [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md) e [Veículo](../entidades/veiculo.md)).
* **Infraestrutura base e tolerância a falhas:** define `BaseRedisCacheService` com serialização JSON customizada (Jackson 3), gerenciamento de [TTL](../glossario/ttl.md), namespaces `prefixo::id`, invalidação imediata por mutação e fallback automático para o banco caso o Redis fique indisponível ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md), [RNF-009](../requisitos/rnf-009-tolerancia-falhas-fallback-cache.md)).
* **Serviços distribuídos (Redis) e local (Caffeine):** especifica `LavaJatoRedisService`, `ServicoRedisService`, `ExpedienteRedisService` e `HorarioDisponivelRedisService` no Redis, além de cache local em memória via Caffeine para `CategoriaVeiculo`, `CategoriaServico` e `DiasDaSemana` ([DEC-001](../decisoes/dec-001-estrategia-cache-hibrida-redis-caffeine.md) e [Arquitetura de Cache](../sinteses/arquitetura-cache.md)).
