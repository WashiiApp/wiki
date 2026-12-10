---
type: Entidade
title: Agendamento
description: Reserva de horário em um Lava-jato associando um veículo e um ou mais serviços, com cálculo de preço, duração e ciclo de status.
tags: [entidade, agendamento]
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

Entidade central do Washii que representa a marcação de atendimento solicitada por um [Cliente](./cliente.md) para um único [Veículo](./veiculo.md) e um ou mais [Serviços](./servico.md) de um [Lava-jato](./lava-jato.md), respeitando capacidade simultânea ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)) e horário de expediente ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 6; RN01, RN03)

No banco PostgreSQL (tabelas `agendamento` e associativa `agendamento_servico`), não há acesso para `anon`; `agendamento` concede `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`), enquanto `agendamento_servico` concede `SELECT`, `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)), sob acesso cruzado restrito ao cliente titular do veículo e ao lava-jato prestador ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.D) O suporte a `DELETE` em `agendamento_servico` frente a [RNF-005](../requisitos/rnf-005-soft-delete.md) está aberto em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), e a granularidade de escrita por perfil entre cliente e lava-jato, em [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md).

**Contradição registrada:** O minimundo[^minimundo] (localização: parágrafo 6) e [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) listam os status `agendado`, `concluído` e `cancelado`, ao passo que [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) citam também o status `em andamento`. Essa divergência foi aberta em [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| data | Data prevista para o atendimento. | Sim | explicita |
| hora | Horário de início previsto para o atendimento. | Sim | explicita |
| preço total | Soma automática dos preços dos serviços para a categoria do veículo ([RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md)). | Sim | explicita |
| duração total | Soma automática das durações dos serviços para a categoria do veículo ([RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md)). | Sim | explicita |
| status | Estado do agendamento (`agendado`, `concluído`, `cancelado`, e possivelmente `em andamento` conforme [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Agendamento associa exatamente um [Veículo](./veiculo.md) (cardinalidade: N para 1).[^minimundo] (localização: parágrafo 6)
* Um(a) Agendamento contém um ou mais [Serviços](./servico.md) por meio da tabela associativa `agendamento_servico` (cardinalidade: N para M, mínimo 1 serviço).[^minimundo] [^seguranca] (localização: minimundo parágrafo 6; segurança Seção 2 e Seção 3.D)
* Um(a) Agendamento pertence a um [Lava-jato](./lava-jato.md) (cardinalidade: N para 1, derivada de [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), onde cada agendamento pertence a um estabelecimento específico).[^regras-de-negocio] [^requisitos] (localização: RN01; tabela RF, linha RF25)
* Um(a) Agendamento origina [Notificações](./notificacao.md) (cardinalidade: 1 para 0..N).[^minimundo] (localização: parágrafo 7)
* Um(a) Agendamento concluído habilita [Avaliação](./avaliacao.md) dos serviços contidos ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).[^regras-de-negocio] (localização: RN07)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
