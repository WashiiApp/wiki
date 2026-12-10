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
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
---

# Descrição

O sistema backend do Washii deve ser desenvolvido em Spring Boot.[^requisitos] (localização: tabela RNF, linha RNF01)

# Critérios de aceitação

* A camada de backend e APIs do sistema deve adotar o ecossistema Spring Boot.
* O backend implementa camada híbrida de [Cache Aside](../glossario/cache-aside.md) com Redis e Caffeine, utilizando serialização JSON customizada (Jackson 3) e fallback automático ao banco ([RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md), [RNF-009](./rnf-009-tolerancia-falhas-fallback-cache.md)).[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, itens 2 a 4)
* **Pendência arquitetural:** A forma de integração entre o backend Spring Boot e o Supabase Auth (`anon`, `authenticated` e `auth.uid()` descritos em [RNF-007](./rnf-007-autenticacao-supabase-auth.md)) para aplicação das políticas RLS no banco está aberta em [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md);[^seguranca] (localização: Seção 2 e Seção 3) a compatibilidade com Jackson 3 e o uso de cache local Caffeine entre réplicas constam em [PEN-021](../pendencias/pen-021-omissao-notificacao-caffeine-distribuido-jackson3.md).

# Rastreabilidade

* Integra-se à persistência definida em [RNF-003](./rnf-003-banco-postgresql.md), à camada de cache em [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md) e [RNF-009](./rnf-009-tolerancia-falhas-fallback-cache.md), à segurança de banco em [RNF-002](./rnf-002-seguranca-rls.md), [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md) e [RNF-007](./rnf-007-autenticacao-supabase-auth.md), e à operação online descrita em [RNF-004](./rnf-004-comunicacao-tempo-real.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
