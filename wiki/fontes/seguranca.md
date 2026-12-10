---
type: Fonte
title: Segurança e Controle de Acesso do sistema Washii
description: Especificação da arquitetura de segurança do banco de dados PostgreSQL do Washii com controle de privilégios (GRANT/REVOKE) e Row Level Security (RLS) via Supabase Auth.
categoria: outro
arquivo_original: raw/seguranca.md
tags: [fonte, seguranca, postgresql, rls, grant, revoke, supabase]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/seguranca.md).

# Resumo

O documento detalha a arquitetura de segurança no banco de dados PostgreSQL do sistema Washii, estruturada em duas camadas:

1. **Controle de Acesso por Objeto (`GRANT`/`REVOKE`)** — segue o [Princípio do Menor Privilégio](../glossario/principio-do-menor-privilegio.md), definindo permissões de tabela para os papéis `anon` ([Visitante](../atores/visitante.md)) e `authenticated` ([Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md) autenticados via Supabase Auth), incluindo tabelas de leitura de domínio, tabelas sem exclusão física e cinco tabelas com suporte explícito a [Hard delete](../glossario/hard-delete.md).
2. **Controle de Acesso por Linha ([Row Level Security](../glossario/row-level-security.md) - RLS)** — garante [isolamento multi-tenant](../glossario/isolamento-multi-tenant.md) usando `auth.uid()` do Supabase Auth em seis módulos de tabelas (Usuários e Perfis, Operação e Catálogo, Módulo do Cliente, Módulo Transacional, Módulo de Contato e Módulo de Avaliações).

# Páginas criadas ou enriquecidas

* **Atores**: [Visitante](../atores/visitante.md), [Cliente](../atores/cliente.md), [Lava-jato](../atores/lava-jato.md).
* **Entidades**: [Telefone](../entidades/telefone.md) (nova, normalizando `telefone` e `usuario_telefone`), além do mapeamento físico e políticas de acesso em [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Veículo](../entidades/veiculo.md), [Agendamento](../entidades/agendamento.md), [Notificação](../entidades/notificacao.md) e [Avaliação](../entidades/avaliacao.md).
* **Requisitos Não Funcionais**: [RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-003](../requisitos/rnf-003-banco-postgresql.md), [RNF-005](../requisitos/rnf-005-soft-delete.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md) e [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md).
* **Regras de Negócio**: [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* **Glossário**: [Princípio do Menor Privilégio](../glossario/principio-do-menor-privilegio.md), [Hard delete](../glossario/hard-delete.md), [Isolamento multi-tenant](../glossario/isolamento-multi-tenant.md), [Row Level Security (RLS)](../glossario/row-level-security.md), [Soft delete](../glossario/soft-delete.md), [Categoria de serviço](../glossario/categoria-de-servico.md) e [Categoria de veículo](../glossario/categoria-de-veiculo.md).
* **Sínteses**: [Arquitetura de Segurança e Controle de Acesso](../sinteses/arquitetura-seguranca.md), [Modelo Conceitual](../sinteses/modelo-conceitual.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
* **Pendências abertas**: [PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md) e [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md).
