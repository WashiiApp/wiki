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
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: acid-cap, resource: /fontes/acid-cap.md, title: Controle de Concorrência Otimista em Agendamentos (ACID e CAP) }
---

# Descrição

Entidade central do Washii que representa a marcação de atendimento solicitada por um [Cliente](./cliente.md) para um único [Veículo](./veiculo.md) e um ou mais [Serviços](./servico.md) de um [Lava-jato](./lava-jato.md), respeitando capacidade simultânea ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)) e horário de expediente ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 6; RN01, RN03)

No banco PostgreSQL (tabelas `agendamento` e associativa `agendamento_servico`), não há acesso para `anon`; `agendamento` concede `SELECT`, `INSERT` e `UPDATE` (sem `DELETE`), enquanto `agendamento_servico` concede `SELECT`, `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)), sob acesso cruzado restrito ao cliente titular do veículo e ao lava-jato prestador ([RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.D) O suporte a `DELETE` em `agendamento_servico` frente a [RNF-005](../requisitos/rnf-005-soft-delete.md) está aberto em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), e a granularidade de escrita por perfil entre cliente e lava-jato, em [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md). Para proteção contra atualizações concorrentes de status na mesma linha, o backend adiciona a coluna/propriedade `versao` (`@Version` do JPA/Hibernate) com retentativas (`@Retryable`) e resposta HTTP `409 Conflict` ([RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md)), embora esse mecanismo não impeça concorrência na criação paralela de reservas distintas ([PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).[^acid-cap] (localização: Resumo, Atividades realizadas e Resultado)

**Contradição registrada:** O minimundo[^minimundo] (localização: parágrafo 6), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) e a anotação do Modelo Conceitual (`Enum (agendado, concluído ou cancelado)`)[^diagrama-mer] (localização: Modelo Conceitual BRMW) listam apenas `agendado`, `concluído` e `cancelado`, ao passo que [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md) citam também o status `em andamento`. Essa divergência está registrada em [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md). O contrato REST `AgendamentoController` reforça exclusivamente os três estados (`AGENDADO`, `CANCELADO` e `CONCLUIDO`), além de exigir `lavaJatoId` diretamente em `AgendamentoRequest` e não receber `motivo_cancelamento` em `/cancelar` ou `/status`.[^contrato-agendamento-controller] (localização: seções Criação e consulta e Alteração de estado) Adicionalmente, nos diagramas MER, `agendamento` não possui chave estrangeira direta para `lava_jato` nem vínculo com `avaliacao` ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)), e também não inclui `motivo_cancelamento` ([PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) Por sua vez, `AgendamentoCriadoResponse` omite `lavaJatoId` e a lista de serviços na consulta ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do agendamento (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| data | Data prevista para o atendimento (`data DATE` no modelo lógico). | Sim | explicita |
| hora | Horário de início previsto para o atendimento (`hora TIME` no modelo lógico). | Sim | explicita |
| preço total | Soma automática dos preços dos serviços para a categoria do veículo (`preco_total FLOAT` no modelo lógico; [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md), ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)). | Sim | explicita |
| duração total | Soma automática das durações dos serviços para a categoria do veículo (`duracao_total TIME` no modelo lógico; [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md), ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)). | Sim | explicita |
| status | Estado do agendamento (`status_agendamento ENUM` no modelo lógico; `Enum (agendado, concluído ou cancelado)` no conceitual; `AGENDADO`, `CANCELADO` e `CONCLUIDO` no contrato REST; ver [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).[^contrato-agendamento-controller] | Sim | explicita |
| versao | Número de versão gerenciado por `@Version` (JPA/Hibernate) para [controle de concorrência otimista](../glossario/controle-de-concorrencia-otimista.md) nas alterações de status ([RNF-010](../requisitos/rnf-010-controle-concorrencia-otimista-agendamento.md); ausente nos diagramas MER, ver [PEN-025](../pendencias/pen-025-concorrencia-criacao-agendamentos-e-versao-mer.md)).[^acid-cap] (localização: Resumo e Atividades realizadas, item 2) | Sim (sistema) | explicita |

# Relacionamentos

* Um(a) Agendamento associa exatamente um [Veículo](./veiculo.md) (cardinalidade: `0..N` para `1` via `id_veiculo` nos diagramas MER).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 6; relacionamento `faz` no Modelo Conceitual e Modelo Lógico)
* Um(a) Agendamento contém um ou mais [Serviços](./servico.md) por meio da tabela associativa `agendamento_servico` (`id`, `id_agendamento`, `id_servico`) (cardinalidade: `0..N` no lógico — permitindo 0 no esquema — vs mínimo 1 serviço no minimundo e em `servico (1, n)` no conceitual — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^seguranca] [^diagrama-mer] (localização: minimundo parágrafo 6; segurança Seção 2 e Seção 3.D; Modelo Conceitual e Lógico BRMW)
* Um(a) Agendamento pertence a um [Lava-jato](./lava-jato.md) (cardinalidade derivada `N` para `1` de [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), confirmada diretamente por `lavaJatoId` em `POST /agendamentos`; nos diagramas MER essa ligação não existe diretamente e ocorre apenas por meio dos serviços em `agendamento_servico` — ver [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^regras-de-negocio] [^requisitos] [^diagrama-mer] [^contrato-agendamento-controller] (localização: RN01; tabela RF, linha RF25; Modelo Conceitual e Lógico BRMW; `AgendamentoController` `POST /agendamentos`)
* Um(a) Agendamento origina [Notificações](./notificacao.md) (cardinalidade: `1` para `1..N` no modelo conceitual `dispara`; `1` para `0..N` no modelo lógico e na wiki — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 7; Modelo Conceitual e Lógico BRMW)
* Um(a) Agendamento concluído habilita [Avaliação](./avaliacao.md) dos serviços contidos segundo [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), embora esse vínculo esteja ausente nos diagramas MER ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^regras-de-negocio] [^diagrama-mer] (localização: RN07; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^acid-cap]: [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](../fontes/acid-cap.md)
