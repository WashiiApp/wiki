---
type: Síntese
title: Arquitetura de Segurança e Controle de Acesso do sistema Washii
description: Consolidação das duas camadas de segurança no banco PostgreSQL (GRANT/REVOKE e RLS via Supabase Auth), matriz de permissões por tabela e pendências abertas.
tags: [sintese, seguranca, postgresql, rls, grant, revoke, supabase]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Visão geral em duas camadas

A segurança de dados no banco [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) do sistema **Washii** opera em duas camadas complementares integradas ao **Supabase Auth** ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)):[^seguranca] (localização: introdução e Seções 1 a 3)

1. **Camada de Objeto (`GRANT`/`REVOKE`)** ([RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)): aplica o [Princípio do Menor Privilégio](../glossario/principio-do-menor-privilegio.md) distinguindo o papel `anon` ([Visitante](../atores/visitante.md)) do papel `authenticated` ([Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md)).
2. **Camada de Linha ([Row Level Security](../glossario/row-level-security.md) - RLS)** ([RNF-002](../requisitos/rnf-002-seguranca-rls.md)): garante [isolamento multi-tenant](../glossario/isolamento-multi-tenant.md) por meio da função `auth.uid()` (UUID do usuário autenticado) e das cláusulas `USING` e `WITH CHECK`, implementando [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).

# Matriz consolidada de permissões por tabela

| Tabela física | Entidade / Domínio | `GRANT` `anon` | `GRANT` `authenticated` | Política RLS (resumo) | Regras e Pendências |
|---|---|---|---|---|---|
| `usuario` | [Usuário](../entidades/usuario.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE` | Apenas próprio registro (`id = auth.uid()`) | [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md) |
| `cliente` | [Cliente](../entidades/cliente.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE` | Apenas próprio perfil (`id = auth.uid()`) | [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md) |
| `lava_jato` | [Lava-jato](../entidades/lava-jato.md) | `SELECT` | `SELECT`, `INSERT`, `UPDATE` | `SELECT` público; `INSERT`/`UPDATE` do dono (`id = auth.uid()`) | [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) |
| `servico` | [Serviço](../entidades/servico.md) | `SELECT` (ativos) | `SELECT`, `INSERT`, `UPDATE` | `SELECT` público para `ativo = true`; escrita do dono | [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) |
| `disponibilidade` | [Dia de Expediente](../entidades/dia-de-expediente.md) | `SELECT` | `SELECT`, `INSERT`, `UPDATE` | `SELECT` público; RLS cita `INSERT`/`UPDATE`/`DELETE` do dono | [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md) |
| `categoria_veiculo_servico` | [Customização de Serviço](../entidades/customizacao-servico.md) | `SELECT` | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | `SELECT` público; escrita e [Hard delete](../glossario/hard-delete.md) do dono | [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md) |
| `veiculo` | [Veículo](../entidades/veiculo.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE` | Exclusivo do cliente titular (`id_cliente = auth.uid()`) | [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) |
| `agendamento` | [Agendamento](../entidades/agendamento.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE` | Acesso cruzado: cliente (seus veículos) e lava-jato (seus serviços) | [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) |
| `agendamento_servico` | Associativa de [Agendamento](../entidades/agendamento.md) e [Serviço](../entidades/servico.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | Vinculado aos agendamentos do escopo do cliente ou lava-jato | [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) |
| `notificacao` | [Notificação](../entidades/notificacao.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE` | Estritamente aos usuários envolvidos no agendamento correspondente | [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md) |
| `telefone` | [Telefone](../entidades/telefone.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | Apenas telefones vinculados a `id_usuario = auth.uid()` | [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md) |
| `usuario_telefone` | Associativa de [Usuário](../entidades/usuario.md) e [Telefone](../entidades/telefone.md) | Sem acesso | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | Apenas associações de `id_usuario = auth.uid()` | [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md) |
| `avaliacao` | [Avaliação](../entidades/avaliacao.md) | `SELECT` | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | `SELECT` público; escrita e [Hard delete](../glossario/hard-delete.md) do cliente autor | [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md) |
| `categoria_servico`, `categoria_veiculo`, `dias_semana` | Tabelas de domínio ([Categoria de serviço](../glossario/categoria-de-servico.md), [Categoria de veículo](../glossario/categoria-de-veiculo.md)) | `SELECT` | `SELECT` | Leitura estática de domínio/apoio | [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) |

# Contradições e decisões pendentes

* **[PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md):** Contradição interna em `seguranca.md` sobre `DELETE` em `disponibilidade` (`GRANT` omite `DELETE`, mas RLS declara `DELETE`).
* **[PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md):** Conflito entre a habilitação de [Hard delete](../glossario/hard-delete.md) em cinco tabelas e a regra geral de [Soft delete](../glossario/soft-delete.md) ([RNF-005](../requisitos/rnf-005-soft-delete.md)), além do efeito sobre [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md).
* **[PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md):** Integração entre o backend Spring Boot ([RNF-001](../requisitos/rnf-001-backend-spring-boot.md)) e o Supabase Auth (`auth.uid()`), e destino da coluna `senha` em `usuario`.
* **[PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md):** Diferenciação de permissões por perfil em `agendamento`/`agendamento_servico`, visualização de serviços inativos pelo dono e no histórico, e filtro `ativo = true` em `lava_jato`.

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
