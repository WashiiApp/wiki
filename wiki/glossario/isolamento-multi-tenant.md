---
type: Termo
title: Isolamento multi-tenant
description: Separação lógica de dados no banco para garantir que cada cliente ou lava-jato acesse e manipule apenas seus próprios registros ou dados públicos.
tags: [glossario, seguranca, rls, multi-tenant]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Propriedade arquitetural de segurança garantida no Washii por políticas de [Row Level Security (RLS)](./row-level-security.md) no PostgreSQL ([RNF-002](../requisitos/rnf-002-seguranca-rls.md)), utilizando o identificador `auth.uid()` do Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)) para assegurar que usuários autenticados ([Cliente](../atores/cliente.md) ou [Lava-jato](../atores/lava-jato.md)) visualizem e manipulem somente os registros que lhes pertencem, os registros de transações em que participam ou dados de domínio público.[^seguranca] (localização: Seção 1 e Seção 3)

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
