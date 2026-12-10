---
type: Decisão
codigo: DEC-001
title: Adoção de estratégia de cache híbrida (Redis + Caffeine) em Cache Aside
description: Registro da decisão arquitetural descrita no laboratório de cache de usar Redis para dados dinâmicos/voláteis, Caffeine para domínio estático e exclusão de dados transacionais de baixa leitura.
tags: [decisao, arquitetura, cache, redis, caffeine]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
---

# Contexto

Consultas frequentes de perfil de estabelecimento, catálogo de serviços, customizações por veículo, expediente semanal e simulação de horários disponíveis sobrecarregam o banco relacional [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) com leituras repetitivas, degradando o tempo de resposta da API em [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md).[^estrategia-cache-aside] (localização: Resumo e Resultado, itens 1 e 2)

# Decisão

Adotar uma arquitetura híbrida sob o padrão [Cache Aside](../glossario/cache-aside.md) (aguardando validação final humana em `verified` para promoção a `stable`):[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, itens 1 a 4)

1. **Redis (cache distribuído)** via `BaseRedisCacheService` com namespaces `prefixo::id`, serialização JSON customizada (Jackson 3), gerenciamento de [TTL](../glossario/ttl.md), invalidação imediata por eventos de mutação e fallback automático ao banco:
   * `LavaJatoRedisService` ([Lava-jato](../entidades/lava-jato.md));
   * `ServicoRedisService` ([Serviço](../entidades/servico.md) e [Customização de Serviço](../entidades/customizacao-servico.md));
   * `ExpedienteRedisService` ([Dia de Expediente](../entidades/dia-de-expediente.md));
   * `HorarioDisponivelRedisService` (horários disponíveis de [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), com TTL curto e invalidação passiva imediata a cada novo agendamento).
2. **Caffeine (cache local em memória)** para dados estáticos globais de domínio sem alteração em tempo de execução: [Categoria de Veículo](../entidades/categoria-veiculo.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Dia da Semana](../entidades/dia-da-semana.md).
3. **Sem cache dedicado** para entidades de baixa leitura e baixa escrita: [Avaliação](../entidades/avaliacao.md), [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md) e [Veículo](../entidades/veiculo.md).

# Alternativas consideradas

* Consultas diretas ao banco relacional sem camada de cache (descartada devido ao alto volume de leituras repetitivas e maior latência, de segundos para milissegundos após o cache).[^estrategia-cache-aside] (localização: Resultado, itens 1 e 2)
* Uso exclusivo de cache distribuído para todas as entidades ou exclusivo de cache local (optou-se pelo modelo híbrido conforme volatilidade e compartilhamento dos dados).[^estrategia-cache-aside] (localização: Resumo e Resultado, item 4)

# Responsável e data

* Origem documentada na fonte de laboratório [Estratégia de Cache Aside](../fontes/estrategia-cache-aside.md) (sem identificação nominal de autor `human:` no documento bruto; pendente de confirmação humana e resolução de [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md) e [PEN-021](../pendencias/pen-021-omissao-notificacao-caffeine-distribuido-jackson3.md)).

# Rastreabilidade

* Origina [RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md) e [RNF-009](../requisitos/rnf-009-tolerancia-falhas-fallback-cache.md).
* Detalhada em [Arquitetura de Cache](../sinteses/arquitetura-cache.md).

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
