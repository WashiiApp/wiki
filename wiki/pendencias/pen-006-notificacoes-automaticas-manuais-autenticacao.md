---
type: Pendência
codigo: PEN-006
title: Disparo de notificações e requisitos ausentes de leitura e autenticação
description: Não está claro se notificações são automáticas ou manuais, nem existem RFs para leitura de notificações e login/autenticação.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: uc01, resource: /fontes/uc01-realizar-agendamento.md, title: Caso de Uso UC01 - Realizar Agendamento }
  - { id: uc13, resource: /fontes/uc13-gerenciar-status-agendamento.md, title: Caso de Uso UC13 - Gerenciar Status do Agendamento }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Pergunta

1. As [Notificações](../entidades/notificacao.md) ([RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md)) são disparadas automaticamente pelo sistema em eventos do agendamento (ex.: criação, cancelamento, conclusão), enviadas manualmente como mensagens entre [Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md), ou ambos?
2. Faltam requisitos funcionais explícitos para listar notificações e atualizar `status de leitura` (`true`/`false`), bem como para autenticação/login e recuperação de senha (embora [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) exija "clientes autenticados" e [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) inclua `senha`). Devemos criar novos RFs para essas lacunas?

# Onde surgiu

* [Minimundo](../fontes/minimundo.md) (parágrafo 7) — afirma "o sistema gerencia o disparo de notificações" e "direcionadas do cliente para o lava-jato, ou vice-versa".
* [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md) — prevê apenas geração de notificações, sem listar visualização ou marcação de leitura.
* [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) — exige "clientes autenticados", sem RF correspondente de login/autenticação em `requisitos.md`.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2 e Seção 3.D) — define autenticação via Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md), gerando [PEN-011](./pen-011-integracao-spring-boot-supabase-auth-rls.md)) e concede `SELECT / INSERT / UPDATE` em `notificacao` aos usuários envolvidos no agendamento, mas sem esclarecer se a inserção é manual ou disparada pelo sistema nem formalizar RFs de login e leitura.
* [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) e [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) — confirmam disparo automático de notificações na criação, conclusão e cancelamento de agendamento; permanece em aberto o envio manual de mensagens, a leitura de notificações e a eventual notificação de avaliações ([PEN-016](./pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md)).
* **Atualização parcial via contratos REST ([AuthController](../fontes/contrato-auth-controller.md) e [NotificacaoController](../fontes/contrato-notificacao-controller.md)):**
  * Foram formalizados [RF-026](../requisitos/rf-026-autenticacao-gestao-sessao.md) (login e logout) e [RF-027](../requisitos/rf-027-consultar-marcar-leitura-notificacoes.md) (listagem paginada/filtrada e marcação `lida: true`).
  * `NotificacaoController` não possui endpoint `POST` para envio manual entre cliente e lava-jato, reforçando disparo automático pelo servidor.
  * Permanecem ausentes endpoints para renovação de token (`refresh`) e recuperação de senha ([PEN-024](./pen-024-lacunas-endpoints-requisitos-contratos-api.md)).

# Opções

1. Confirmar modelo híbrido ou automático de notificações e adicionar RFs específicos para autenticação/gestão de sessão e visualização/marcação de leitura de notificações.
2. Tratar login e leitura de notificações como requisitos implícitos de autenticação/notificação, registrando RFs derivados na wiki.

# Impacto

Sem essa definição, há lacuna funcional no fluxo de autenticação (necessário para [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [RNF-002](../requisitos/rnf-002-seguranca-rls.md)) e no uso real do atributo `status de leitura` de [Notificação](../entidades/notificacao.md).
