---
type: Fonte
title: Contrato de API - AuthController
description: Especificação dos endpoints REST de cadastro de clientes e lava-jatos, login e logout no backend do Washii.
categoria: outro
arquivo_original: raw/contrato-auth-controller.md
tags: [fonte, contrato-api, auth, autenticacao, cadastro]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-auth-controller.md).

# Resumo

O documento especifica o contrato REST do `AUTH_CONTROLLER`, responsável pelo registro de novos perfis, autenticação e encerramento de sessão no Washii:

* **Cadastro de Cliente (`POST /auth/register/cliente`):** recebe `email`, `senha` (8–72 caracteres), `cidade`, `estado` (2 letras), `cpf` (11 dígitos), `nome` e `sobrenome`; retorna `201 Created`, `400` para dados inválidos ou rejeição pelo provedor de autenticação, `409` para conta ou CPF duplicado e `502` em falha do provedor.
* **Cadastro de Lava-jato (`POST /auth/register/lava-jato`):** recebe `email`, `senha`, `cidade`, `estado`, `razaoSocial`, `nomeFantasia`, `fluxoSimultaneo`, `cnpj`, `numero`, `logradouro`, `bairro`, `cep` e `coordenadas` (`latitude`, `longitude`); retorna `201 Created`, `400`, `409` (conta/CNPJ duplicado) e `502`.
* **Login (`POST /auth/login`):** recebe `email` e `senha` (até 72 caracteres) e retorna `200 OK` com `access_token`, `refresh_token` e `expires_in` (ou `401 Unauthorized` para credenciais inválidas e `502` para falha no provedor).
* **Logout (`POST /auth/logout`):** exige header `Authorization: Bearer <token>` e retorna `204 No Content`, `401` (token inválido), `502` (falha no provedor) ou `500` (header `Authorization` ausente).

# Páginas criadas ou enriquecidas

* **Entidades:** [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [Telefone](../entidades/telefone.md).
* **Requisitos:** [RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md), [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md), [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md), [RF-026](../requisitos/rf-026-autenticacao-gestao-sessao.md), [RNF-001](../requisitos/rnf-001-backend-spring-boot.md), [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md).
* **Regras de Negócio:** [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md), [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* **Pendências:** [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md), [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md), [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md), [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
