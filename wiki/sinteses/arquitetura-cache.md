---
type: Síntese
title: Arquitetura de Cache do sistema Washii
description: Consolidação da estratégia híbrida de Cache Aside (Redis + Caffeine), matriz Leitura × Escrita das entidades, serviços implementados e pendências em aberto.
tags: [sintese, arquitetura, cache, redis, caffeine, performance]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Visão geral da arquitetura híbrida

A camada de cache do backend em [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md) adota o padrão [Cache Aside](../glossario/cache-aside.md) de forma híbrida para reduzir consultas repetitivas de alta frequência ao [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)) e garantir resiliência com fallback automático em caso de queda do Redis ([RNF-009](../requisitos/rnf-009-tolerancia-falhas-fallback-cache.md)).[^estrategia-cache-aside] (localização: Resumo e Resultado)

```mermaid
flowchart LR
    API["Spring Boot API"] --> Caff["Caffeine (Cache Local)"]
    API --> Base["BaseRedisCacheService (Jackson 3 + TTL)"]
    Base --> Redis["Redis (prefixo::id)"]
    Base -. "Fallback se Redis indisponivel" .-> PG["PostgreSQL"]
    API -- "Cache miss / Mutacao (invalida)" --> PG
```

# Matriz operacional Leitura x Escrita

| Quadrante | Entidades / Visões | Camada adotada | Política de consistência |
|---|---|---|---|
| **Alta leitura / Baixa escrita** (dinâmicos) | [Lava-jato](../entidades/lava-jato.md) (incluindo URL de foto em `fotos-perfil`), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md) | Redis | [TTL](../glossario/ttl.md) + invalidação imediata por eventos de mutação (confirmado também para `PATCH /lavajatos/{id}/foto-perfil` via `lavaJatoCache.invalidarCache(id)`) |
| **Alta leitura / Baixa escrita** (estáticos globais) | [Categoria de Veículo](../entidades/categoria-veiculo.md), [Categoria de Serviço](../entidades/categoria-servico.md), [Dia da Semana](../entidades/dia-da-semana.md) | Caffeine (memória local) | Dados estruturais globais sem alteração em tempo de execução |
| **Alta leitura / Alta escrita** | Horários disponíveis ([RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md)) | Redis | TTL curto + invalidação imediata na criação, cancelamento pelo cliente (`cancelarPeloCliente`) e alteração de status pelo lava-jato (`atualizarStatus`) |
| **Baixa leitura / Baixa escrita** | [Avaliação](../entidades/avaliacao.md), [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md) (incluindo foto de perfil no Storage), [Veículo](../entidades/veiculo.md) | Sem cache dedicado | Consulta e gravação diretas no PostgreSQL (com mídia externalizada em S3, [RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md)) |
| **Baixa leitura / Alta escrita** | Não se aplica | - | - |

# Serviços e componentes implementados

* **`BaseRedisCacheService`**: classe abstrata centralizada que padroniza leitura, serialização JSON customizada (Jackson 3), gerenciamento de [TTL](../glossario/ttl.md), namespaces `prefixo::id` e fallback automático para o banco de dados em indisponibilidade do Redis.[^estrategia-cache-aside] (localização: Resumo, Atividades realizadas item 2 e Resultado itens 3 e 5)
* **`LavaJatoRedisService`**: cache do perfil cadastral e dados gerais do [Lava-jato](../entidades/lava-jato.md), invalidado também na troca da foto de perfil (`lavaJatoCache.invalidarCache(id)`) e com menor payload ao armazenar apenas a URL pública da imagem em vez de `byte[]`.[^estrategia-cache-aside] [^object-store] (localização: `estrategia-cache-aside` Atividades realizadas item 3; `object_store` LavaJatoService e Resultado)
* **`ServicoRedisService`**: cache do catálogo de [Serviços](../entidades/servico.md) e [Customizações de Serviço](../entidades/customizacao-servico.md) (preço/duração por categoria de veículo).[^estrategia-cache-aside] (localização: Atividades realizadas, item 3)
* **`ExpedienteRedisService`**: cache dos horários de funcionamento semanais ([Dia de Expediente](../entidades/dia-de-expediente.md)).[^estrategia-cache-aside] (localização: Atividades realizadas, item 3)
* **`HorarioDisponivelRedisService`**: cache dinâmico de horários livres por data, com TTL curto e invalidação imediata em novos agendamentos, cancelamentos pelo cliente e atualizações de status pelo lava-jato.[^estrategia-cache-aside] [^acid-cap] (localização: `estrategia-cache-aside` Atividades realizadas item 3; `acid_cap` Atividades realizadas item 8)
* **Caffeine Local**: mapeamento em memória local do servidor de `CategoriaVeiculo`, `CategoriaServico` e `DiasDaSemana`.[^estrategia-cache-aside] (localização: Atividades realizadas, item 4)

# Pendências em aberto

* **[PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md):** Detalhamento de eventos cruzados de invalidação (cancelamentos, alterações de status, expediente, capacidade e duração), valores concretos de TTL e compatibilidade com visibilidade de ativos/inativos sob [RLS](../requisitos/rnf-002-seguranca-rls.md).
* **[PEN-021](../pendencias/pen-021-omissao-notificacao-caffeine-distribuido-jackson3.md):** Classificação omitida de [Notificação](../entidades/notificacao.md) e [Telefone](../entidades/telefone.md), sincronização de Caffeine em múltiplas instâncias e versão alvo do Spring Boot para Jackson 3.

[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
