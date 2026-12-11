---
type: Requisito Não Funcional
codigo: RNF-003
codigo_original: RNF03
title: Utilizar banco de dados PostgreSQL
description: O sistema deve utilizar um banco de dados relacional PostgreSQL.
tags: [requisito-nao-funcional, banco-de-dados, postgresql]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Descrição

O sistema deve utilizar um banco de dados relacional PostgreSQL.[^requisitos] (localização: tabela RNF, linha RNF03)

O documento de segurança confirma a adoção do PostgreSQL com controle de privilégios por objeto (`GRANT`/`REVOKE`), [Row Level Security (RLS)](../glossario/row-level-security.md) e integração com Supabase Auth (`auth.uid()`).[^seguranca] (localização: introdução e Seções 1 a 3) Além disso, o banco é protegido contra consultas repetitivas de alta frequência pela camada de [Cache Aside](../glossario/cache-aside.md) ([RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md)), atua como destino de fallback automático em indisponibilidade do Redis ([RNF-009](./rnf-009-tolerancia-falhas-fallback-cache.md)),[^estrategia-cache-aside] (localização: Resumo e Atividades realizadas, item 2) mantém a coluna de controle de versão para `@Version` de [Agendamento](../entidades/agendamento.md) ([RNF-010](./rnf-010-controle-concorrencia-otimista-agendamento.md)),[^acid-cap] e deixa de armazenar dados binários (`byte[]`) de fotos de perfil ao persistir apenas a URL pública textual do [Object Storage](../glossario/object-storage.md) ([RNF-011](./rnf-011-armazenamento-objetos-s3-fotos-perfil.md)).[^object-store] (localização: Resultado, item 1)

# Critérios de aceitação

* Toda a persistência relacional e recursos como [RLS](./rnf-002-seguranca-rls.md), controle de privilégios `GRANT`/`REVOKE` ([RNF-006](./rnf-006-controle-privilegios-grant-revoke.md)) e [soft delete](./rnf-005-soft-delete.md) devem ser implementados sobre PostgreSQL.

# Rastreabilidade

* Suporta [RNF-001](./rnf-001-backend-spring-boot.md), [RNF-002](./rnf-002-seguranca-rls.md), [RNF-005](./rnf-005-soft-delete.md), [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md), [RNF-007](./rnf-007-autenticacao-supabase-auth.md), [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md), [RNF-009](./rnf-009-tolerancia-falhas-fallback-cache.md), [RNF-010](./rnf-010-controle-concorrencia-otimista-agendamento.md) e [RNF-011](./rnf-011-armazenamento-objetos-s3-fotos-perfil.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
