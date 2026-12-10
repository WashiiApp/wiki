---
type: Requisito Funcional
codigo: RF-024
codigo_original: RF24
title: Disponibilizar painel gerencial de relatórios operacionais
description: O sistema deve disponibilizar um painel gerencial de relatórios operacionais para os estabelecimentos do tipo lava-jato.
tags: [requisito-funcional, relatorios, painel-gerencial, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve disponibilizar um painel gerencial de relatórios operacionais para os estabelecimentos do tipo [Lava-jato](../atores/lava-jato.md).[^requisitos] (localização: tabela RF, linha RF24)

# Critérios de aceitação

* O painel deve ser restrito ao perfil [Lava-jato](../atores/lava-jato.md).
* As métricas, indicadores, períodos de agrupamento e formatos de relatório ainda não estão especificados ([PEN-003](../pendencias/pen-003-escopo-painel-gerencial-relatorios.md)).

# Rastreabilidade

* Envolve as entidades [Lava-jato](../entidades/lava-jato.md), [Agendamento](../entidades/agendamento.md), [Serviço](../entidades/servico.md) e [Avaliação](../entidades/avaliacao.md).
* Sem regra de negócio específica associada nas fontes atuais ([PEN-003](../pendencias/pen-003-escopo-painel-gerencial-relatorios.md)).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
