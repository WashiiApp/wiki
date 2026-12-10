---
type: Termo
title: Row Level Security (RLS)
description: Mecanismo de segurança em banco de dados que aplica políticas de controle de acesso a nível de linha.
tags: [glossario, seguranca, postgresql, rls]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Política de segurança a nível de linha aplicada no banco de dados relacional PostgreSQL ([RNF-003](../requisitos/rnf-003-banco-postgresql.md)) para proteger o acesso aos dados de acordo com o requisito [RNF-002](../requisitos/rnf-002-seguranca-rls.md).[^requisitos] (localização: tabela RNF, linha RNF02)

Na arquitetura do Washii, o RLS opera como segunda camada complementar aos privilégios de objeto (`GRANT`/`REVOKE`, [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), garantindo [isolamento multi-tenant](../glossario/isolamento-multi-tenant.md) por meio da função `auth.uid()` do Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)) e das cláusulas `USING` (filtragem de linhas existentes em `SELECT`, `UPDATE` e `DELETE`) e `WITH CHECK` (validação de dados em `INSERT` e `UPDATE`).[^seguranca] (localização: Seção 1 e Seção 3)

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
