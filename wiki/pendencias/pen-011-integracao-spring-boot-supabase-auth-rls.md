---
type: Pendência
codigo: PEN-011
title: Integração entre Spring Boot, Supabase Auth e políticas RLS
description: Falta definir como o backend Spring Boot propagará os papéis anon/authenticated e auth.uid() do Supabase Auth ao PostgreSQL e se a coluna senha permanece em usuario.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
---

# Pergunta

1. Como o backend desenvolvido em Spring Boot ([RNF-001](../requisitos/rnf-001-backend-spring-boot.md)) irá se integrar ao **Supabase Auth** ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)) para que o PostgreSQL avalie corretamente os papéis `anon`/`authenticated` e a função `auth.uid()` nas políticas RLS ([RNF-002](../requisitos/rnf-002-seguranca-rls.md))?
2. Com a adoção do Supabase Auth (`id = auth.uid()`), o atributo `senha` especificado em [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) para [Usuário](../entidades/usuario.md) será gerenciado exclusivamente pelo esquema `auth.users` do Supabase (removendo a coluna `senha` da tabela pública `usuario`) ou continuará persistido na aplicação?
3. Dado que `anon` não tem `INSERT` em `usuario`, `cliente` ou `lava_jato`, o cadastro de conta ocorre primeiro no Supabase Auth e somente depois (já como `authenticated`) nos registros de perfil?

# Onde surgiu

* [RNF-001](../requisitos/rnf-001-backend-spring-boot.md) e [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) (`requisitos.md`) — especificam backend em Spring Boot e atributo `senha` no cadastro básico de usuário.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2 e Seção 3) — especifica usuários logados via Supabase Auth (`anon` e `authenticated`), identificação por `auth.uid()` (UUID) e exige `authenticated` para `INSERT` em `usuario`, `cliente` e `lava_jato`.
* [PEN-006](./pen-006-notificacoes-automaticas-manuais-autenticacao.md) — já apontava a ausência de RFs para login/autenticação.
* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — a entidade/tabela `usuario` não possui a coluna `senha` (em linha com a delegação ao Supabase Auth), mas o modelo lógico define `id` como `INT` em vez de `UUID` ([PEN-017](./pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).
* **Atualização via contrato REST ([AuthController](../fontes/contrato-auth-controller.md)):** Confirma que o backend Spring Boot recebe `senha` no registro/login e atua como intermediário com o provedor de autenticação externo (`502 Bad Gateway` em falha do provedor, retorno de `access_token` e `refresh_token`), resolvendo o item 3 na camada de API mas mantendo em aberto como as conexões ao PostgreSQL propagam `auth.uid()` e as políticas RLS (item 1).

# Opções

1. Autenticar via Supabase Auth no frontend/API, validar o JWT no Spring Boot e executar transações no PostgreSQL assumindo a role `authenticated`/`anon` com claims JWT configuradas por transação (`SET LOCAL`), delegando a senha exclusivamente ao Supabase Auth (`auth.users`).
2. Permitir que parte das consultas passe pela API do Supabase (PostgREST com RLS nativo) e que o Spring Boot atue apenas em regras de negócio complexas (como validação de capacidade e cálculos), definindo claramente qual papel de banco o Spring Boot utiliza.

# Impacto

Sem essa definição arquitetural, conexões JDBC padrão do Spring Boot costumam usar um usuário de serviço com privilégios elevados (que contorna RLS) ou não populam `auth.uid()`, invalidando na prática as camadas de segurança definidas em [RNF-002](../requisitos/rnf-002-seguranca-rls.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md).
