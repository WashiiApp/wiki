---
type: Regra de Negócio
codigo: RN-010
title: Isolamento Transacional Cruzado entre Cliente e Lava-jato
description: Restringe o acesso e manipulação de agendamentos, itens de serviço do agendamento e notificações estritamente ao cliente titular do veículo e ao lava-jato prestador envolvidos na transação.
tags: [regra-de-negocio, seguranca, rls, agendamento, notificacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Regra

Quando um usuário autenticado (`authenticated`) tentar visualizar ou manipular registros do módulo transacional (`agendamento`, `agendamento_servico` e `notificacao`), então o sistema deve aplicar acesso cruzado controlado:[^seguranca] (localização: Seção 3.D)

* Em [Agendamento](../entidades/agendamento.md) (`agendamento`), o [Cliente](../atores/cliente.md) pode visualizar e gerenciar apenas os agendamentos vinculados aos seus [Veículos](../entidades/veiculo.md), e o [Lava-jato](../atores/lava-jato.md) pode visualizar e gerenciar apenas os agendamentos destinados aos seus [Serviços](../entidades/servico.md).[^seguranca] (localização: Seção 3.D)
* Em `agendamento_servico`, o acesso (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) é restrito aos agendamentos pertencentes ao escopo do cliente ou lava-jato envolvido.[^seguranca] (localização: Seção 3.D)
* Em [Notificação](../entidades/notificacao.md) (`notificacao`), o acesso (`SELECT`, `INSERT`, `UPDATE`) é restrito estritamente aos usuários envolvidos na transação do agendamento correspondente.[^seguranca] (localização: Seção 3.D)

# Exceções

* **Lacunas e contradições relacionadas:**
  * A política de `agendamento` e `agendamento_servico` não especifica restrições diferenciadas por operação/coluna entre Cliente e Lava-jato (ex.: impedimento de o cliente alterar status para `concluído` conforme [RN-004](./rn-004-ciclo-de-vida-agendamento.md) ou alterar itens após a criação), o que foi aberto em [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md).
  * A permissão de `DELETE` ([Hard delete](../glossario/hard-delete.md)) em `agendamento_servico` frente a [RNF-005](../requisitos/rnf-005-soft-delete.md) está em aberto em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).
  * Nos contratos REST, `AgendamentoController` exige token Bearer em todas as rotas e valida titularidade de cliente/lava-jato (retornando `400` na divergência), enquanto `NotificacaoController` deixa as rotas públicas na configuração atual e só valida titularidade quando um token válido é enviado ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).[^contrato-agendamento-controller] [^contrato-notificacao-controller]

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — acesso cruzado limitado ao cliente dono do veículo e ao lava-jato prestador.
* [Notificação](../entidades/notificacao.md) — acesso restrito às partes envolvidas no agendamento vinculado.
* [Veículo](../entidades/veiculo.md) e [Serviço](../entidades/servico.md) — utilizados como vínculo de escopo para validar a titularidade do agendamento.

# Rastreabilidade

* Rege [RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md), [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md), [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md), [RF-017](../requisitos/rf-017-agendamentos-dia-corrente-lava-jato.md), [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md), [RF-022](../requisitos/rf-022-pesquisa-agendamento-placa.md) e [RF-027](../requisitos/rf-027-consultar-marcar-leitura-notificacoes.md).

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
