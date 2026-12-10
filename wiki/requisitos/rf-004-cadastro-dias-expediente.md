---
type: Requisito Funcional
codigo: RF-004
codigo_original: RF04
title: Cadastrar dias de expediente do lava-jato
description: Os Lava-jatos devem cadastrar seus dias de expediente com dia da semana e horários de início e término.
tags: [requisito-funcional, lava-jato, expediente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve permitir que os [Lava-jatos](../atores/lava-jato.md) cadastrem seus [Dias de Expediente](../entidades/dia-de-expediente.md), definindo o dia da semana (segunda a domingo), o horário de início e o horário de término do trabalho.[^requisitos] [^minimundo] (localização: tabela RF, linha RF04; minimundo parágrafo 3)

# Critérios de aceitação

* Os registros cadastrados passam a limitar os horários válidos de agendamento conforme [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
* Questões sobre múltiplos turnos no mesmo dia e feriados constam em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Rastreabilidade

* Regido por [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
* Envolve as entidades [Dia de Expediente](../entidades/dia-de-expediente.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
