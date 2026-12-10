---
type: Requisito Funcional
codigo: RF-025
codigo_original: RF25
title: Exibir apenas horários disponíveis do lava-jato
description: O sistema deve exibir ao cliente apenas os horários disponíveis de um lava-jato específico.
tags: [requisito-funcional, agendamento, disponibilidade, horario]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve exibir ao [Cliente](../atores/cliente.md) apenas os horários disponíveis de um [Lava-jato](../entidades/lava-jato.md) específico.[^requisitos] (localização: tabela RF, linha RF25)

# Critérios de aceitação

* Apenas horários dentro dos [Dias de Expediente](../entidades/dia-de-expediente.md) do estabelecimento podem ser exibidos ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)).
* Horários cuja ocupação por atendimentos ativos atinja ou ultrapasse a capacidade simultânea devem ser ocultados ou bloqueados ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).
* A granularidade dos horários e o tratamento da duração total dos serviços estão pendentes em [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md).

# Rastreabilidade

* Regido por [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
* Envolve as entidades [Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md) e [Agendamento](../entidades/agendamento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
