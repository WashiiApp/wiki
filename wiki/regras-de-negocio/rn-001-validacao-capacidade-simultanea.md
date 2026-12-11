---
type: Regra de Negócio
codigo: RN-001
codigo_original: RN01
title: Validação de Capacidade Simultânea
description: Impede a confirmação de um agendamento quando os atendimentos ativos atingem ou ultrapassam a capacidade simultânea do lava-jato.
tags: [regra-de-negocio, agendamento, capacidade]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Regra

Quando um cliente solicitar a confirmação de um [Agendamento](../entidades/agendamento.md) em um [Lava-jato](../entidades/lava-jato.md) e horário, então o sistema deve contabilizar os atendimentos ativos (com status `agendado` ou `em andamento`) naquele estabelecimento e horário e impedir o registro se o limite de [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) for atingido ou ultrapassado.[^regras-de-negocio] [^minimundo] (localização: RN01; minimundo parágrafo 6)

# Exceções

* Nenhuma exceção explícita nas fontes.
* **Contradição e ambiguidade:** Esta regra inclui o status `em andamento` como atendimento ativo, divergindo do minimundo e de [RN-004](./rn-004-ciclo-de-vida-agendamento.md), que não listam esse status ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)). Além disso, não está definido se a contagem de simultaneidade considera apenas o horário de início ou toda a janela da duração total do agendamento ([PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md)), e o bloqueio otimista por linha em [Agendamento](../entidades/agendamento.md) ([RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md)) não impede que duas criações simultâneas ultrapassem a capacidade ([PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).[^acid-cap] (localização: `acid_cap` Resultado, parágrafo 2)

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — tem a criação bloqueada se a capacidade estiver esgotada.
* [Lava-jato](../entidades/lava-jato.md) — fornece o limite de capacidade de atendimento simultâneo.

# Rastreabilidade

* Rege [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
