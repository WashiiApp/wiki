---
type: Requisito Não Funcional
codigo: RNF-007
title: Utilizar Supabase Auth para autenticação e identificação de sessão
description: O sistema deve autenticar usuários via Supabase Auth e utilizar a função auth.uid() para identificar o UUID do usuário autenticado nas políticas de segurança do banco.
tags: [requisito-nao-funcional, seguranca, autenticacao, supabase, rls]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
---

# Descrição

O sistema deve gerenciar a autenticação de usuários logados (papel `authenticated`, englobando [Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md)) por meio do **Supabase Auth**, utilizando a função `auth.uid()` no PostgreSQL para capturar o UUID do usuário autenticado na requisição e aplicá-lo nas políticas de [Row Level Security (RLS)](../glossario/row-level-security.md).[^seguranca] (localização: Seção 2 e Seção 3)

# Critérios de aceitação

* Requisições autenticadas devem expor o UUID do usuário via `auth.uid()` para avaliação de titularidade nas políticas RLS de [RNF-002](./rnf-002-seguranca-rls.md).[^seguranca] (localização: Seção 3)
* Requisições sem autenticação devem operar sob o papel `anon` ([Visitante](../atores/visitante.md)).[^seguranca] (localização: Seção 2)
* Nos contratos REST, o `AuthController` (`POST /auth/register/*`, `POST /auth/login` e `POST /auth/logout`) integra o backend Spring Boot ao provedor de autenticação externo para emissão e invalidação de tokens Bearer (`access_token`, `refresh_token`, `expires_in`).[^contrato-auth-controller] (localização: seções Cadastro e Autenticação e Gestão de Sessão)
* **Pendências em aberto:** A propagação de sessão/RLS entre o backend Spring Boot e o Supabase Auth permanece em [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md); a ausência de rotas de `refresh` e recuperação de senha consta em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md) e [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).

# Rastreabilidade

* Regido por [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md).
* Suporta [RNF-002](./rnf-002-seguranca-rls.md) e [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md), e relaciona-se com [RNF-001](./rnf-001-backend-spring-boot.md), [RF-002](./rf-002-cadastro-informacoes-basicas-usuario.md) e [RF-026](./rf-026-autenticacao-gestao-sessao.md).
* Envolve as entidades [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
