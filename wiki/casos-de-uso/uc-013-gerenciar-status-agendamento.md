---
type: Caso de Uso
codigo: UC-013
codigo_original: UC13
title: Gerenciar Status do Agendamento
description: Permite que o Lava-jato conclua ou cancele agendamentos vinculados ao estabelecimento, notificando automaticamente o Cliente e liberando capacidade em caso de cancelamento.
tags: [caso-de-uso, agendamento, status, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc13, resource: /fontes/uc13-gerenciar-status-agendamento.md, title: Caso de Uso UC13 - Gerenciar Status do Agendamento }
---

# Ator

* Principal: [Lava-jato](../atores/lava-jato.md)
* Secundários: [Cliente](../atores/cliente.md) (recebe a notificação da mudança de status)

# Objetivo

Permitir que o [Lava-jato](../atores/lava-jato.md) transite um [Agendamento](../entidades/agendamento.md) entre os estados do seu ciclo de vida, confirmando o atendimento como `concluído` ou registrando `cancelado` por parte do estabelecimento.[^uc13] (localização: Seção 1 - Resumo)

# Pré-condições

* O lava-jato deve estar devidamente cadastrado e autenticado no sistema.
* Deve existir ao menos um agendamento com status `agendado` vinculado ao lava-jato.[^uc13] (localização: Seção 3; nota: não contempla `em andamento`, reforçando [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md))

# Fluxo principal

1. O lava-jato acessa a lista de agendamentos do dia ([UC-015](./uc-015-consultar-agendamentos-do-dia.md)) ou o histórico de agendamentos (`UC14`, ainda não ingerido).
2. O sistema exibe os agendamentos com status `agendado` com a opção de alterar o status.
3. O lava-jato seleciona um agendamento e escolhe "Marcar como Concluído".
4. O sistema solicita a confirmação da ação.
5. O lava-jato confirma.
6. O sistema atualiza o status do agendamento para `concluído` conforme [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
7. O sistema gera e envia uma notificação automática ao cliente informando a conclusão do serviço.
8. O sistema exibe mensagem de confirmação de sucesso ao lava-jato.[^uc13] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Cancelar agendamento pelo lava-jato):** O lava-jato seleciona um agendamento `agendado` e escolhe "Cancelar Agendamento"; o sistema solicita confirmação e, opcionalmente, um motivo do cancelamento (atributo ainda não modelado, ver [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)). Após confirmação, o sistema atualiza o status para `cancelado` ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)), libera a capacidade simultânea referente ao horário (a fonte cita incorretamente `RN03` em vez de [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), ver [PEN-013](../pendencias/pen-013-referencias-incorretas-rn-e-limite-periodo-relatorios.md)), envia notificação automática ao cliente e retorna ao passo 8.[^uc13] (localização: Seção 6, FA01)

# Fluxos de exceção

* **EX01 (Tentativa de alterar status de agendamento já finalizado):** Se o lava-jato tentar alterar o status de um agendamento já `concluído` ou `cancelado`, o sistema impede a alteração por serem estados finais ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md)) e exibe alerta.[^uc13] (localização: Seção 7, EX01)
* **EX02 (Tentativa de conclusão antes do horário agendado):** Se o lava-jato tentar marcar como `concluído` um agendamento cuja data/hora ainda não chegou, o sistema exibe alerta de confirmação; caso confirmado, prossegue normalmente a partir do passo 6.[^uc13] (localização: Seção 7, EX02)

# Pós-condições

* O status do [Agendamento](../entidades/agendamento.md) é atualizado no banco de dados.
* Uma [Notificação](../entidades/notificacao.md) automática é enviada ao cliente informando a mudança de status (enriquece [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md)).
* Se o novo status for `concluído`, o agendamento passa a ficar disponível para avaliação em [UC-017](./uc-017-avaliar-servico-realizado.md).
* Se o novo status for `cancelado`, a capacidade simultânea do horário é liberada.[^uc13] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md).
* Aplica [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Manipula as entidades [Agendamento](../entidades/agendamento.md) e [Notificação](../entidades/notificacao.md).

[^uc13]: [Caso de Uso UC13 - Gerenciar Status do Agendamento](../fontes/uc13-gerenciar-status-agendamento.md)
