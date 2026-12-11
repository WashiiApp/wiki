---
type: Pendência
codigo: PEN-020
title: Invalidação cruzada de cache, valores de TTL e compatibilidade com RLS
description: Faltam definir os eventos completos de invalidação de horários/serviços, os valores exatos de TTL e como o cache Redis respeita filtros de visibilidade RLS e registros inativos.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Pergunta

1. Além da criação de um novo agendamento, quais outras mutações invalidam `HorarioDisponivelRedisService` (já confirmado em [Controle de Concorrência Otimista em Agendamentos](../fontes/acid-cap.md) para cancelamento pelo cliente em [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md) e alteração de status pelo lava-jato em [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md); restam confirmar alteração de [Dia de Expediente](../entidades/dia-de-expediente.md), alteração de capacidade simultânea do [Lava-jato](../entidades/lava-jato.md) e alteração de duração em [Customização de Serviço](../entidades/customizacao-servico.md))? E quais mutações além da foto de perfil (`lavaJatoCache.invalidarCache(id)`, confirmada em [Estratégia de Object Storage](../fontes/object-store.md)) invalidam `LavaJatoRedisService` e `ServicoRedisService`?
2. Quais são os valores numéricos exatos de [TTL](../glossario/ttl.md) para cada serviço Redis (`LavaJatoRedisService`, `ServicoRedisService`, `ExpedienteRedisService` e o "TTL curto" de `HorarioDisponivelRedisService`)?
3. Como `LavaJatoRedisService` e `ServicoRedisService` garantem conformidade com [RNF-002](../requisitos/rnf-002-seguranca-rls.md) e [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) na exibição de registros ativos vs. inativos para `anon` e para o dono ([PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md))?

# Onde surgiu

* [Estratégia de Cache Aside](../fontes/estrategia-cache-aside.md) (Atividades realizadas, itens 2 e 3) — menciona "TTL curto e invalidação passiva imediata a cada novo agendamento" e "invalidação imediata por eventos de mutação", sem detalhar valores de TTL, eventos cruzados nem interação com RLS.
* [Arquitetura de Segurança e Controle de Acesso](../sinteses/arquitetura-seguranca.md) e [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) — restringem leitura anônima de `servico` a `ativo = true` e exigem separação por perfil.
* **Atualização parcial via laboratórios:** [Controle de Concorrência Otimista em Agendamentos](../fontes/acid-cap.md) (Atividades realizadas, item 8) confirmou invalidação do cache de horários disponíveis nas operações `cancelarPeloCliente` e `atualizarStatus`; [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md) (`LavaJatoService`) confirmou invalidação de `LavaJatoRedisService` (`lavaJatoCache.invalidarCache(id)`) ao atualizar a foto de perfil.

# Opções

1. Documentar a matriz completa de eventos de invalidação por serviço Redis (incluindo cancelamentos, mudanças de status, expediente, capacidade e duração), definir TTLs explícitos e separar namespaces ou filtros no cache entre vitrine pública (`ativo = true`) e visão administrativa do dono.
2. Manter o cache Redis restrito exclusivamente às consultas públicas de vitrine ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)), deixando consultas administrativas autenticadas irem diretamente ao PostgreSQL via RLS.

# Impacto

Sem essa definição, cancelamentos, edições de expediente ou inativações de serviços podem deixar horários ou catálogos obsoletos em cache, além de haver risco de exposição de serviços inativos a visitantes anônimos em conflito com [RNF-002](../requisitos/rnf-002-seguranca-rls.md).
