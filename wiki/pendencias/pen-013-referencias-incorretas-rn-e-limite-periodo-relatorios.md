---
type: Pendência
codigo: PEN-013
title: Referências incorretas a regras de negócio nos casos de uso e limite de período em relatórios
description: UC13 referencia RN03 para capacidade simultânea (que é RN01) e UC19 referencia RN05 (veículo ativo) para limites de período de relatórios, sem definir o limite máximo.
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc13, resource: /fontes/uc13-gerenciar-status-agendamento.md, title: Caso de Uso UC13 - Gerenciar Status do Agendamento }
  - { id: uc19, resource: /fontes/uc19-gerar-relatorios-operacionais.md, title: Caso de Uso UC19 - Gerar Relatórios Operacionais }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Pergunta

1. Em [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md), a referência a `RN03` ao tratar da liberação de capacidade de atendimento simultâneo deve ser corrigida para [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)?
2. Em [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md), qual regra de negócio deve reger a validação de período (`data inicial <= data final`) e o limite máximo de intervalo para geração de relatórios (visto que `RN05` em `regras-de-negocio.md` trata de [Validação de Veículo Ativo](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)), e qual é o valor desse limite máximo (ex.: 90 dias, 180 dias ou 1 ano)?

# Onde surgiu

* [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) (`raw/UC13-gerenciar-status-agendamento.md`, Seção 4 pós-condição 4 e Seção 6 FA01 passo 5) — cita `RN03` para liberação de capacidade simultânea, mas `RN03` é [Restrição de Horário de Expediente](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
* [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md) (`raw/UC19-gerar-relatorios-operacionais.md`, Seção 5 passo 5, Seção 7 EX01 e EX03) — cita `RN05` para validar período e limite máximo de intervalo em relatórios, mas `RN05` é [Validação de Veículo Ativo](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md), e nenhuma regra em `regras-de-negocio.md` define limite de período para relatórios.

# Opções

1. Corrigir a rastreabilidade de `UC13` para `RN01` e criar uma regra de negócio formal específica para validação e limite máximo de período de relatórios (definindo o número de dias/meses permitido) para substituir a citação errada a `RN05` em `UC19`.
2. Remover o limite máximo de intervalo em `UC19` (mantendo apenas a validação `data inicial <= data final` via paginação) e corrigir os links nos documentos fonte.

# Impacto

Impede a rastreabilidade correta entre casos de uso e regras de negócio e deixa sem critério testável o fluxo de exceção `EX03` de [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md) ([RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md)).
