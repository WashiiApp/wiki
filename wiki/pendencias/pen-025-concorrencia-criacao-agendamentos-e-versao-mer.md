---
type: Pendência
codigo: PEN-025
title: Concorrência na criação de novos agendamentos e ausência da coluna versao no MER
description: O bloqueio otimista protege alterações na mesma linha de agendamento, mas não impede que criações simultâneas ultrapassem a capacidade simultânea; além disso, a coluna versao não consta no MER.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Pergunta

1. Qual estratégia de coordenação ou bloqueio será adotada na criação de novos agendamentos (`POST /agendamentos`, [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md)) para impedir que duas requisições simultâneas em linhas diferentes ultrapassem a [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md))?
2. O atributo `versao` (`@Version` em [Agendamento](../entidades/agendamento.md), [RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md)) deve ser incorporado formalmente ao Modelo Conceitual e ao Modelo Lógico ([Diagramas MER](../fontes/diagrama-mer.md)), especificando tipo numérico (`BIGINT` ou `INTEGER NOT NULL DEFAULT 0`) e impacto nas políticas de `UPDATE`?

# Onde surgiu

* [Controle de Concorrência Otimista em Agendamentos](../fontes/acid-cap.md) (Atividades realizadas, item 2; Resultado, parágrafo 2) — afirma explicitamente que o `@Version` implementado em `Agendamento` protege alterações na mesma linha, mas "não impede, por si só, que duas novas reservas em linhas diferentes ocupem o mesmo horário ou ultrapassem a capacidade simultânea do lava-jato", exigindo coordenação adicional.
* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — a tabela `agendamento` não contempla a coluna `versao`.

# Opções

1. Adotar coordenação transacional na criação de reservas (por exemplo, bloqueio pessimista `SELECT ... FOR UPDATE` sobre a linha de `lava_jato`, *advisory lock* por `(lava_jato_id, data)` no [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) ou isolamento `SERIALIZABLE` com retentativa) e adicionar `versao BIGINT/INT NOT NULL DEFAULT 0` ao MER de `agendamento`.
2. Manter apenas validação de leitura no serviço sem lock na criação (risco de *overbooking* concorrente) e documentar `versao` apenas como coluna técnica de JPA fora do modelo conceitual.

# Impacto

Sem uma estratégia de coordenação na criação de reservas, duas requisições concorrentes podem ler a mesma contagem de vagas e gravar dois agendamentos simultâneos além de `fluxo_simultaneo`, violando [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md).
