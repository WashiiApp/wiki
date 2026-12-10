---
type: Requisito Não Funcional
codigo: RNF-002
codigo_original: RNF02
title: Proteger acesso a dados com Row Level Security
description: O acesso aos dados no banco deve ser protegido por políticas de segurança a nível de linha (Row Level Security - RLS).
tags: [requisito-nao-funcional, seguranca, banco-de-dados, rls]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

O acesso aos dados no banco de dados deve ser protegido por políticas de segurança a nível de linha ([Row Level Security](../glossario/row-level-security.md) - RLS).[^requisitos] (localização: tabela RNF, linha RNF02)

Na especificação de segurança do banco, o RLS atua como segunda camada (em conjunto com [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md)), garantindo [isolamento multi-tenant](../glossario/isolamento-multi-tenant.md) por meio da função `auth.uid()` do Supabase Auth ([RNF-007](./rnf-007-autenticacao-supabase-auth.md)) e cláusulas `USING` e `WITH CHECK` sobre os módulos de Usuários e Perfis, Operação e Catálogo, Módulo do Cliente, Módulo Transacional, Módulo de Contato e Módulo de Avaliações.[^seguranca] (localização: Seção 1 e Seção 3)

# Critérios de aceitação

* Políticas RLS devem estar habilitadas nas tabelas do banco de dados [PostgreSQL](./rnf-003-banco-postgresql.md) para isolar os registros acessíveis por cada usuário ou estabelecimento, comparando a titularidade com `auth.uid()`.[^seguranca] (localização: Seção 3)
* A leitura pública em vitrine deve obedecer a [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), o isolamento por titularidade a [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e o acesso cruzado em agendamentos e notificações a [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* **Pendências em aberto:** Contradição sobre `DELETE` em `disponibilidade` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)), integração com Spring Boot ([PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md)) e granularidade de políticas entre perfis e visualização de inativos ([PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md)).

# Rastreabilidade

* Regido por [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Depende de [RNF-003](./rnf-003-banco-postgresql.md), [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md) e [RNF-007](./rnf-007-autenticacao-supabase-auth.md).
* Consolidado na síntese [Arquitetura de Segurança e Controle de Acesso](../sinteses/arquitetura-seguranca.md).
* Envolve a segurança de acesso às entidades [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [Telefone](../entidades/telefone.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Veículo](../entidades/veiculo.md), [Agendamento](../entidades/agendamento.md), [Notificação](../entidades/notificacao.md) e [Avaliação](../entidades/avaliacao.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
