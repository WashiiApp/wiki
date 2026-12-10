---
type: Fonte
title: Caso de Uso UC10 - Consultar Disponibilidade
description: Especificação do caso de uso UC10 detalhando a consulta de dias e horários disponíveis pelo Cliente considerando expediente, duração total, ocupação e capacidade simultânea.
categoria: outro
arquivo_original: raw/UC10-consultar-disponibilidade.md
tags: [fonte, caso-de-uso, uc10, disponibilidade, agendamento]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/UC10-consultar-disponibilidade.md).

# Resumo

Especificação do caso de uso [UC-010 Consultar Disponibilidade](../casos-de-uso/uc-010-consultar-disponibilidade.md) (`UC10`), definindo o cálculo de horários livres considerando duração total dentro do expediente (`EX02`), verificação de capacidade simultânea durante todo o intervalo necessário (`EX04`), vedação a datas/horários retroativos (`EX05`, [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md)) e revalidação contra concorrência (`EX06`).

# Páginas relacionadas

* Caso de uso: [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md).
* Regra de negócio extraída: [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md).
* Pendências relacionadas: [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md) e [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md).
