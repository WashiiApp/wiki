---
type: Pendência
codigo: PEN-021
title: Omissão de Notificação/Telefone na matriz de cache, Caffeine em múltiplas instâncias e Jackson 3
description: A estratégia de cache omite Notificação e Telefone, assume dados estáticos imutáveis em cache local Caffeine e cita Jackson 3 sem detalhar versão do Spring Boot.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T10:45:00-03:00 }
verified: []
sources:
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Pergunta

1. Como as entidades [Notificação](../entidades/notificacao.md) (ligada à comunicação em tempo real de [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md)) e [Telefone](../entidades/telefone.md) se encaixam na classificação operacional de leitura/escrita (permanecem fora do cache, ou `Notificação` utiliza Redis Pub/Sub para tempo real)?
2. Caso novas [Categorias de Serviço](../entidades/categoria-servico.md) sejam adicionadas em produção (dependendo da resolução de [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md)), como o cache local **Caffeine** (`CategoriaVeiculo`, `CategoriaServico`, `DiasDaSemana`) será invalidado entre múltiplas instâncias do backend sem reinicialização?
3. A referência a **Jackson 3** na serialização JSON de `BaseRedisCacheService` pressupõe qual versão específica do [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md) (ex.: Spring Boot 4 / Spring Framework 7)?

# Onde surgiu

* [Estratégia de Cache Aside](../fontes/estrategia-cache-aside.md) (Resumo e Atividades realizadas, itens 1 e 4) — classifica 11 entidades/visões nos quadrantes sem citar [Notificação](../entidades/notificacao.md) nem [Telefone](../entidades/telefone.md), afirma que dados estáticos não sofrem alterações em tempo de execução e menciona "Jackson 3".

# Opções

1. Classificar explicitamente `Notificação` e `Telefone` como "Baixa leitura / Baixa escrita" (ou definir canal específico de mensageria para `Notificação` em [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md)), configurar TTL de renovação periódica ou broadcast Redis para o Caffeine caso categorias mudem, e registrar a versão alvo do Spring Boot compatível com Jackson 3.
2. Confirmar que `CategoriaVeiculo`, `CategoriaServico` e `DiasDaSemana` são estritamente imutáveis por migração de banco/deploy, dispensando invalidação distribuída no Caffeine.

# Impacto

Afeta o alinhamento entre a camada de cache ([RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)), a comunicação em tempo real ([RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md)), a gestão de categorias ([PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md)) e as dependências técnicas do projeto em [RNF-001](../requisitos/rnf-001-backend-spring-boot.md).
