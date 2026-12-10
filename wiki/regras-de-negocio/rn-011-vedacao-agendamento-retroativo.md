---
type: Regra de Negócio
codigo: RN-011
title: Vedação de Agendamento ou Consulta em Data e Horário Retroativos
description: Impede que o Cliente consulte disponibilidade ou realize agendamentos para datas ou horários anteriores ao momento atual.
tags: [regra-de-negocio, agendamento, disponibilidade, validacao-temporal]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc01, resource: /fontes/uc01-realizar-agendamento.md, title: Caso de Uso UC01 - Realizar Agendamento }
  - { id: uc10, resource: /fontes/uc10-consultar-disponibilidade.md, title: Caso de Uso UC10 - Consultar Disponibilidade }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Regra

Quando um [Cliente](../atores/cliente.md) tentar consultar disponibilidade ou realizar um [Agendamento](../entidades/agendamento.md) em uma data ou horário anterior ao momento atual (retroativo), então o sistema deve impedir a seleção do período e exibir um alerta informando que não é possível consultar ou agendar horários retroativos.[^uc01] [^uc10] (localização: UC01 Seção 7 EX04; UC10 Seção 7 EX05) Os contratos REST confirmam explicitamente essa regra em `POST /agendamentos` (`"A data e hora do agendamento devem ser futuras."`) e em `GET /lavajatos/{id}/horarios-disponiveis` (`"A data consultada não pode estar no passado."`).[^contrato-agendamento-controller] [^contrato-lava-jato-controller] (localização: `AgendamentoController` `POST /agendamentos`; `LavaJatoController` seção Horários disponíveis)

# Exceções

* Nenhuma exceção registrada nas fontes.

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — restringe os atributos `data` e `hora` a valores presentes ou futuros.
* [Dia de Expediente](../entidades/dia-de-expediente.md) — restringe a consulta de disponibilidade a períodos não retroativos.

# Rastreabilidade

* Rege [RF-010](../requisitos/rf-010-solicitacao-agendamento.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).
* Aplicada em [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) e [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md).

[^uc01]: [Caso de Uso UC01 - Realizar Agendamento](../fontes/uc01-realizar-agendamento.md)
[^uc10]: [Caso de Uso UC10 - Consultar Disponibilidade](../fontes/uc10-consultar-disponibilidade.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
