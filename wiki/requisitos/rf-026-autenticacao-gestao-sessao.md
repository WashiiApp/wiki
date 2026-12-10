---
type: Requisito Funcional
codigo: RF-026
title: Autenticar usuários e gerenciar sessão
description: O sistema deve permitir que usuários cadastrados realizem login com e-mail e senha e encerrem a sessão via logout autenticado.
tags: [requisito-funcional, autenticacao, login, logout, sessao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
---

# Descrição

O sistema deve permitir que usuários dos perfis [Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md) realizem autenticação por e-mail e senha (`POST /auth/login`), obtendo `access_token`, `refresh_token` e `expires_in`, e encerrem a sessão ativa por meio de logout com token Bearer (`POST /auth/logout`).[^contrato-auth-controller] (localização: seções Cadastro e Autenticação e Gestão de Sessão)

# Critérios de aceitação

* O login deve validar o formato de e-mail e o limite máximo de 72 caracteres para a senha, retornando `401 Unauthorized` (`"E-mail ou senha inválidos."`) em caso de credenciais inválidas ou `502 Bad Gateway` se o provedor de autenticação falhar.[^contrato-auth-controller] (localização: seção Cadastro e Autenticação, `POST /auth/login`)
* O logout deve exigir o header `Authorization: Bearer <token>` e retornar `204 No Content` em caso de sucesso.[^contrato-auth-controller] (localização: seção Gestão de Sessão, `POST /auth/logout`)
* **Pendências em aberto:** O retorno `500 Internal Server Error` quando o header `Authorization` está ausente no logout consta em [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md), e a ausência de endpoints de renovação (`refresh`) e recuperação de senha consta em [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md) e [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).

# Rastreabilidade

* Regido por [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md) e relacionado a [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md).
* Relacionado a [RF-001](./rf-001-cadastro-usuarios-perfis.md) e [RNF-007](./rnf-007-autenticacao-supabase-auth.md).
* Envolve a entidade [Usuário](../entidades/usuario.md).

[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
