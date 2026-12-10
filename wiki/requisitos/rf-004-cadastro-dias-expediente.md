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
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve permitir que os [Lava-jatos](../atores/lava-jato.md) cadastrem seus [Dias de Expediente](../entidades/dia-de-expediente.md), definindo o dia da semana (segunda a domingo), o horário de início e o horário de término do trabalho.[^requisitos] [^minimundo] (localização: tabela RF, linha RF04; minimundo parágrafo 3)

# Critérios de aceitação

* Os registros cadastrados passam a limitar os horários válidos de agendamento conforme [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
* Os contratos `POST`, `GET`, `PUT` e `DELETE /lavajatos/{id}/expedientes` validam que `horarioTermino` seja posterior a `horarioInicio` ([RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md)) e exigem `diaSemanaId` (`UUID`), ainda sem endpoint dedicado para listar dias da semana ([PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md)).[^contrato-lava-jato-controller] (localização: seção Expediente)
* Questões sobre múltiplos turnos no mesmo dia e feriados constam em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).

# Rastreabilidade

* Regido por [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md) e [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* Envolve as entidades [Dia de Expediente](../entidades/dia-de-expediente.md), [Dia da Semana](../entidades/dia-da-semana.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
