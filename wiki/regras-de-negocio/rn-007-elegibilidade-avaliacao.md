---
type: Regra de Negócio
codigo: RN-007
codigo_original: RN07
title: Elegibilidade para Avaliação
description: Restringe o envio de avaliação a clientes autenticados com agendamento concluído do serviço e veda duplicidade por atendimento.
tags: [regra-de-negocio, avaliacao, agendamento, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Regra

Quando um [Cliente](../atores/cliente.md) tentar enviar uma [Avaliação](../entidades/avaliacao.md) para um [Serviço](../entidades/servico.md), então o sistema deve permitir o envio somente se o cliente estiver autenticado, possuir um [Agendamento](../entidades/agendamento.md) com status `concluído` que contenha aquele serviço e ainda não tiver registrado feedback para o mesmo atendimento.[^regras-de-negocio] [^minimundo] (localização: RN07; minimundo parágrafo 5)

# Exceções

* **Lacuna relacionada:** Embora exija cliente autenticado, não há requisito funcional específico de login/autenticação listado em `requisitos.md` ([PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md)).

# Entidades afetadas

* [Avaliação](../entidades/avaliacao.md) — restringe criação por elegibilidade e impede duplicidade por atendimento.
* [Agendamento](../entidades/agendamento.md) — comprova realização com status `concluído`.
* [Serviço](../entidades/servico.md) — alvo da avaliação.
* [Cliente](../entidades/cliente.md) — autor autenticado da avaliação.

# Rastreabilidade

* Rege [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
