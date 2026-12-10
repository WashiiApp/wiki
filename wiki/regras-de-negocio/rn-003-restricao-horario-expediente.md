---
type: Regra de Negócio
codigo: RN-003
codigo_original: RN03
title: Restrição de Horário de Expediente
description: Restringe a realização de agendamentos aos dias da semana e intervalos de horário cadastrados pelo lava-jato.
tags: [regra-de-negocio, agendamento, expediente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Regra

Quando um [Cliente](../entidades/cliente.md) solicitar um [Agendamento](../entidades/agendamento.md), então o sistema só pode permitir o registro se a data e o horário escolhidos estiverem dentro dos [Dias de Expediente](../entidades/dia-de-expediente.md) (dia da semana, horário de início e horário de término) previamente cadastrados pelo [Lava-jato](../entidades/lava-jato.md).[^regras-de-negocio] [^minimundo] (localização: RN03; minimundo parágrafo 3)

# Exceções

* Nenhuma exceção explícita nas fontes.
* **Ambiguidades:** Não está especificado se o término do serviço (`hora + duração total`) também deve respeitar o horário de término do expediente ([PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md)), nem como tratar múltiplos turnos ou feriados ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)).

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — restringe datas e horários válidos de marcação.
* [Dia de Expediente](../entidades/dia-de-expediente.md) — define os dias da semana e intervalos permitidos.
* [Lava-jato](../entidades/lava-jato.md) — configura o expediente do estabelecimento.

# Rastreabilidade

* Rege [RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
