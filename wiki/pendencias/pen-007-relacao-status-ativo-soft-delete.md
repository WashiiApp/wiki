---
type: Pendência
codigo: PEN-007
title: Relação entre status ativo e soft delete e bloqueio de inativos
description: Falta esclarecer se status ativo e soft delete são o mesmo mecanismo e se serviços ou lava-jatos inativos bloqueiam novos agendamentos.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Pergunta

1. O campo `status ativo (true/false)` presente em [Usuário](../entidades/usuario.md), [Veículo](../entidades/veiculo.md) e [Serviço](../entidades/servico.md) é o próprio mecanismo de [soft delete](../glossario/soft-delete.md) exigido em [RNF-005](../requisitos/rnf-005-soft-delete.md), ou haverá coluna dedicada (ex.: `deleted_at`) separada do status de ativação/desativação de negócio?
2. [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) bloqueia agendamentos apenas para `Veículo` inativo. Serviços com `status ativo = false` ou Lava-jatos com `status ativo = false` também devem ser impedidos de receber novos agendamentos e ocultados nas pesquisas ([RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md))?

# Onde surgiu

* [RNF-005](../requisitos/rnf-005-soft-delete.md) — exige soft delete para preservar registros e históricos.
* [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-007](../requisitos/rf-007-dados-veiculo.md) e [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md) — definem `status ativo (true/false)`.
* [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) — diferencia explicitamente "status alterado para inativo" de "excluídos da conta".
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2 e Seção 3.A/3.B) — filtra `servico` por `ativo = true` na leitura pública, mas não aplica filtro análogo em `lava_jato` ([PEN-012](./pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md)) e habilita [Hard delete](../glossario/hard-delete.md) em cinco tabelas ([PEN-010](./pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).

# Opções

1. Separar conceito de negócio (`ativo`: pausa temporária de veículo/serviço/conta) do conceito de persistência (`deleted_at` para soft delete de exclusões), e criar regras análogas à [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) para impedir agendamentos em serviços/lava-jatos inativos.
2. Usar um único campo booleano para ambos os propósitos, mantendo visível apenas o histórico de agendamentos vinculados.

# Impacto

Impacta diretamente a modelagem física no [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md), as políticas [RLS](../requisitos/rnf-002-seguranca-rls.md) e a consistência dos agendamentos e pesquisas.
