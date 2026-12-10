---
type: Termo
title: TTL (Time-To-Live)
description: Tempo máximo de permanência de uma chave armazenada em cache antes de expirar automaticamente.
tags: [glossario, arquitetura, cache, redis]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
---

# Definição

Parâmetro de expiração temporal gerenciado pela classe `BaseRedisCacheService` no Redis ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)) para limitar o tempo de validade dos registros em cache, sendo configurado especificamente como **TTL curto** no `HorarioDisponivelRedisService` devido à alta volatilidade dos horários disponíveis.[^estrategia-cache-aside] (localização: Atividades realizadas, itens 2 e 3)

Os valores numéricos exatos de TTL por serviço ainda não foram especificados e estão abertos em [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md).

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
