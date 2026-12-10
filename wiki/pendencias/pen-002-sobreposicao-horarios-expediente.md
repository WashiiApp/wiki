---
type: Pendência
codigo: PEN-002
title: Cálculo de sobreposição na capacidade simultânea e limite de expediente
description: Falta definir se a capacidade simultânea e o expediente consideram a duração total do atendimento e qual a granularidade dos slots.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: uc10, resource: /fontes/uc10-consultar-disponibilidade.md, title: Caso de Uso UC10 - Consultar Disponibilidade }
---

# Pergunta

1. A validação de capacidade simultânea ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md)) verifica apenas agendamentos iniciados na mesma `hora` exata ou verifica interseção de intervalos `[hora, hora + duração total)`?
2. Um agendamento pode iniciar dentro do expediente e ter `hora + duração total` após o `horário de término` ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)), ou todo o atendimento precisa caber no expediente?
3. Qual a granularidade dos horários exibidos em [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md) (ex.: intervalos fixos de 30 min, 60 min ou configurável por lava-jato)?

# Onde surgiu

* [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) — menciona "no mesmo estabelecimento e horário" sem explicitar sobreposição por `duração total`.
* [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md) — restringe agendamentos ao horário de início e término do expediente.
* [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md) — calcula `duração total`.
* [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md) — exibe apenas horários disponíveis ao cliente.
* **Atualização parcial via [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md):** `EX02` e `EX04` confirmam explicitamente que a duração total deve caber antes do encerramento do expediente e que a capacidade simultânea é verificada durante todo o intervalo completo necessário (respondendo aos itens 1 e 2); permanece em aberto apenas a granularidade dos slots (item 3).

# Opções

1. Validar sobreposição real pelo intervalo `[hora, hora + duração total)` e exigir que `hora + duração total <= horário de término`, usando granularidade fixa ou configurável de slots.
2. Validar apenas por slot discreto de início (`hora`), ignorando duração excedente na concorrência entre horários consecutivos.

# Impacto

Define o algoritmo central de disponibilidade ([RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md)) e validação de concorrência ([RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md), [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).
