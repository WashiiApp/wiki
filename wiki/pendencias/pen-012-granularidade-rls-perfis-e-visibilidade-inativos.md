---
type: Pendência
codigo: PEN-012
title: Granularidade das políticas RLS entre perfis e visibilidade de registros inativos
description: Faltam definições sobre restrições por perfil em agendamento/agendamento_servico, visibilidade de serviços e lava-jatos inativos e um provável erro tipográfico no exemplo SQL.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
---

# Pergunta

1. Nas tabelas `agendamento` e `agendamento_servico`, como o RLS ou a camada de aplicação garantem as restrições de papel definidas em [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) (por exemplo: apenas o [Cliente](../atores/cliente.md) pode criar agendamentos via `INSERT`; o Cliente só pode alterar status para `cancelado` e não para `concluído` nem alterar preço/duração; e itens de `agendamento_servico` não devem ser alterados ou excluídos em agendamentos já concluídos)?
2. Na tabela `servico`, como a política `SELECT` descrita restringe a leitura pública a `ativo = true`, o [Lava-jato](../atores/lava-jato.md) proprietário terá política adicional para visualizar seus próprios serviços inativos (`ativo = false`) a fim de gerenciá-los ou reativá-los ([RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md))? E os clientes conseguirão visualizar o nome/detalhe de serviços posteriormente inativados em seu histórico de agendamentos ([RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md))?
3. Na tabela `lava_jato`, a política `SELECT` pública também deve filtrar apenas estabelecimentos com `ativo = true` (relacionado a [PEN-007](./pen-007-relacao-status-ativo-soft-delete.md)), ou estabelecimentos inativos permanecem visíveis para busca?
4. No exemplo SQL da Seção 3 de `seguranca.md`, consta `ON categorias_veiculo` (no plural), enquanto o restante do documento usa `categoria_veiculo` (no singular); trata-se apenas de erro tipográfico no exemplo ilustrativo?

# Onde surgiu

* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 3, exemplo SQL e subseções A, B e D) — define `SELECT / INSERT / UPDATE` para cliente e lava-jato em `agendamento`, `SELECT / INSERT / UPDATE / DELETE` em `agendamento_servico`, `SELECT` público em `lava_jato` sem menção a `ativo = true` e `SELECT` público em `servico` apenas para `ativo = true`.
* [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) e [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md) — estabelecem papéis distintos por operação e acesso contínuo ao histórico.
* **Confirmação funcional via [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md) (`FA03` e Pós-condições):** Determina explicitamente que serviços desativados continuam visíveis para o próprio lava-jato na área de gerenciamento e nos agendamentos já vinculados, confirmando a necessidade de ampliar a política `SELECT` de `servico` além de `ativo = true`.

# Opções

1. Refinar as políticas RLS de `agendamento` e `agendamento_servico` separando cláusulas `FOR INSERT`, `FOR UPDATE` e `FOR DELETE` por perfil e status, adicionar política `SELECT` em `servico` para o proprietário e para participantes de agendamentos históricos, e alinhar o filtro `ativo = true` na vitrine de `lava_jato`.
2. Manter o RLS focado apenas no isolamento de titularidade ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)) e delegar validações de transição de estado, imutabilidade de histórico e regras de colunas à camada de backend ([RNF-001](../requisitos/rnf-001-backend-spring-boot.md)), ainda ajustando a visibilidade `SELECT` de serviços inativos para o dono e para o histórico.

# Impacto

Políticas `UPDATE`/`DELETE` amplas demais em `agendamento` e `agendamento_servico` podem permitir violação de [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) se houver acesso direto ao banco, enquanto uma política `SELECT` restrita apenas a `ativo = true` em `servico` pode impedir o lava-jato de reativar serviços ou quebrar a exibição de históricos passados.
