---
type: Pendência
codigo: PEN-022
title: Segurança permissiva em rotas de Lava-jato e Notificação, avaliação sem token e códigos HTTP
description: Contratos deixam rotas privadas públicas em LavaJatoController e NotificacaoController, permitem avaliar sem token, retornam 500 sem token em duas rotas e usam 400 para falha de titularidade.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Pergunta

1. As rotas de escrita de [LavaJatoController](../fontes/contrato-lava-jato-controller.md) (`PUT/PATCH/DELETE /lavajatos/...`, `expedientes`, `servicos`, `precos`, `avaliacoes`) e todas as rotas de [NotificacaoController](../fontes/contrato-notificacao-controller.md) (`GET /notificacoes/...`, `PATCH /notificacoes/{id}/ler`) devem passar a exigir autenticação obrigatória (`Authorization: Bearer <token>`) no filtro de segurança, em alinhamento com [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [Segurança e Controle de Acesso](../fontes/seguranca.md)?
2. O comportamento de `POST /lavajatos/{lavaJatoId}/servicos/{servicoId}/avaliacoes`, que atualmente aceita requisições sem token informando apenas `clienteId` no corpo JSON, será corrigido para exigir cliente autenticado conforme [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md)?
3. O retorno `500 Internal Server Error` na ausência de token em `POST /auth/logout` e `PATCH /lavajatos/{lavaJatoId}/servicos/{servicoId}/status` deve ser corrigido para `401 Unauthorized`?
4. A violação de titularidade (usuário autenticado tentando operar recurso de outro titular), que atualmente retorna `400 Bad Request` em `ClienteController`, `AgendamentoController`, `LavaJatoController` e `NotificacaoController`, será mantida como `400` ou ajustada para `403 Forbidden`?

# Onde surgiu

* [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md) (introdução, `PATCH .../servicos/{servicoId}/status` e `POST .../avaliacoes`) — afirma que "a configuração atual deixa estas rotas públicas", documenta `500` quando o token está ausente em `PATCH .../status` e permite enviar `clienteId` sem token em `POST .../avaliacoes`.
* [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md) (introdução) — afirma que "a configuração atual deixa essas rotas públicas" e só confere titularidade se um token válido for enviado.
* [Contrato de API - AuthController](../fontes/contrato-auth-controller.md) (`POST /auth/logout`) — retorna `500 Internal Server Error` quando o header `Authorization` está ausente.
* [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md) e [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md) — retornam `400 Bad Request` para falhas de titularidade.
* [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [Segurança e Controle de Acesso](../fontes/seguranca.md) — proíbem acesso anônimo a notificações e operações de escrita, exigindo cliente autenticado em avaliações.

# Opções

1. Endurecer a configuração do Spring Security para exigir Bearer token em todas as rotas privadas (mantendo públicas apenas `GET /lavajatos/{id}`, `GET /lavajatos/proximos`, `GET /lavajatos/{id}/expedientes`, `GET /lavajatos/{id}/servicos`, `GET /lavajatos/{id}/servicos/{servicoId}`, `GET .../avaliacoes`, `GET .../precos`, `GET .../horarios-disponiveis`, `GET /categorias-*` e `/auth/register/*` + `/auth/login`), corrigir `logout` e `PATCH .../status` para `401`, exigir token em `POST .../avaliacoes` e padronizar falha de titularidade como `403 Forbidden`.
2. Manter `400 Bad Request` por compatibilidade de contrato existente nas validações de titularidade, mas corrigir obrigatoriamente a exposição pública de `NotificacaoController`, rotas de escrita de `LavaJatoController`, `POST .../avaliacoes` sem token e os retornos `500` por token ausente.

# Impacto

Exposição pública de notificações privadas ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)), possibilidade de falsificação de identidade (`clienteId`) ao publicar avaliações sem token ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)) e falhas `500` em chamadas sem credenciais no backend ([RNF-001](../requisitos/rnf-001-backend-spring-boot.md), [RNF-002](../requisitos/rnf-002-seguranca-rls.md)).
