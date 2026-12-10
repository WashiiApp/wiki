---
type: Entidade
title: Cliente
description: Especialização de Usuário que possui nome completo, gerencia veículos, solicita agendamentos e avalia serviços.
tags: [entidade, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

Especialização de [Usuário](./usuario.md) que representa os clientes finais do sistema Washii, responsáveis por gerenciar seus [Veículos](./veiculo.md), solicitar [Agendamentos](./agendamento.md) e publicar [Avaliações](./avaliacao.md).[^minimundo] (localização: parágrafos 2, 4, 5 e 6)

No banco PostgreSQL (tabela `cliente`), não há acesso para `anon`; `SELECT`, `INSERT` e `UPDATE` são restritos estritamente ao próprio perfil autenticado (`id = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.A)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| nome completo | Nome civil completo do cliente ([RF-005](../requisitos/rf-005-cadastro-nome-cliente.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Cliente é uma especialização de [Usuário](./usuario.md) (cardinalidade: 1 para 1).[^minimundo] (localização: parágrafo 2)
* Um(a) Cliente gerencia [Veículo](./veiculo.md) (cardinalidade: 1 para 1..N segundo o texto "gerenciar um ou mais veículos"; verificar se pode cadastrar conta antes de cadastrar veículo).[^minimundo] (localização: parágrafo 4)
* Um(a) Cliente solicita [Agendamento](./agendamento.md) indiretamente por meio de seus [Veículos](./veiculo.md) e diretamente como solicitante/cancelador ([RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md)).[^minimundo] (localização: parágrafo 6)
* Um(a) Cliente publica [Avaliação](./avaliacao.md) para serviços de agendamentos concluídos ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 5; RN07)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
