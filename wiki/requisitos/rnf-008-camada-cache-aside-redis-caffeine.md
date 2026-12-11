---
type: Requisito Não Funcional
codigo: RNF-008
title: Implementar camada de cache híbrida com estratégia Cache Aside (Redis e Caffeine)
description: O backend deve aplicar Cache Aside com Redis para dados dinâmicos e Caffeine para dados estáticos globais, com serialização JSON e invalidação por mutação.
tags: [requisito-nao-funcional, performance, cache, redis, caffeine, spring-boot]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Descrição

O backend em [Spring Boot](./rnf-001-backend-spring-boot.md) deve implementar uma camada de cache híbrida utilizando a estratégia [Cache Aside](../glossario/cache-aside.md) para reduzir consultas repetitivas de alta frequência ao banco [PostgreSQL](./rnf-003-banco-postgresql.md) e acelerar o tempo de resposta.[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, itens 1 a 4)

A arquitetura divide os dados entre cache distribuído (**Redis**) para entidades dinâmicas ou voláteis e cache local em memória (**Caffeine**) para tabelas estáticas globais de domínio.[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, itens 3 e 4)

# Critérios de aceitação

* O Redis deve atender por meio de serviços especializados baseados em `BaseRedisCacheService`, utilizando serialização JSON customizada (Jackson 3), gerenciamento de [TTL](../glossario/ttl.md) e namespaces padronizados no formato `prefixo::id`: `LavaJatoRedisService` ([Lava-jato](../entidades/lava-jato.md), invalidado também na atualização da foto de perfil via `lavaJatoCache.invalidarCache(id)`), `ServicoRedisService` ([Serviço](../entidades/servico.md) e [Customização de Serviço](../entidades/customizacao-servico.md)), `ExpedienteRedisService` ([Dia de Expediente](../entidades/dia-de-expediente.md)) e `HorarioDisponivelRedisService` (horários disponíveis de [RF-025](./rf-025-exibicao-horarios-disponiveis.md) com TTL curto e invalidação imediata não só em novos agendamentos, mas também no cancelamento pelo cliente e na atualização de status pelo lava-jato).[^estrategia-cache-aside] [^acid-cap] [^object-store] (localização: `estrategia-cache-aside` Atividades realizadas item 3; `acid_cap` Atividades realizadas item 8; `object_store` LavaJatoService)
* O Caffeine deve manter em memória local do servidor as entidades estáticas globais [Categoria de Veículo](../entidades/categoria-veiculo.md) (`CategoriaVeiculo`), [Categoria de Serviço](../entidades/categoria-servico.md) (`CategoriaServico`) e [Dia da Semana](../entidades/dia-da-semana.md) (`DiasDaSemana`).[^estrategia-cache-aside] (localização: Atividades realizadas, item 4)
* Mutações nos dados cacheados devem disparar invalidação imediata para preservar consistência; entidades classificadas como baixa leitura e baixa escrita ([Avaliação](../entidades/avaliacao.md), [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md) e [Veículo](../entidades/veiculo.md)) não devem ser cacheadas por essa camada.[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, item 1)
* **Pendências em aberto:** Definição dos valores de TTL, grafo completo de eventos de invalidação e compatibilidade com políticas RLS em [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md); omissão de [Notificação](../entidades/notificacao.md), sincronização de Caffeine em múltiplas instâncias e versão do Jackson 3 em [PEN-021](../pendencias/pen-021-omissao-notificacao-caffeine-distribuido-jackson3.md).

# Rastreabilidade

* Suporta [RNF-001](./rnf-001-backend-spring-boot.md), protege [RNF-003](./rnf-003-banco-postgresql.md) e opera em conjunto com [RNF-009](./rnf-009-tolerancia-falhas-fallback-cache.md).
* Impacta diretamente os fluxos de [RF-025](./rf-025-exibicao-horarios-disponiveis.md), [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md), [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) e [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md), além da regra de vitrine pública [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md).
* Documentado na decisão [DEC-001](../decisoes/dec-001-estrategia-cache-hibrida-redis-caffeine.md) e consolidado na síntese [Arquitetura de Cache](../sinteses/arquitetura-cache.md).

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
