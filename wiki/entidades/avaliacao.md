---
type: Entidade
title: Avaliação
description: Feedback publicado por um Cliente autenticado sobre um Serviço realizado em um Agendamento concluído.
tags: [entidade, avaliacao, feedback]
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
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

Entidade que registra a opinião de um [Cliente](./cliente.md) sobre um [Serviço](./servico.md) prestado, condicionada à existência de um [Agendamento](./agendamento.md) com status `concluído` e sem duplicidade por atendimento ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 5; RN07)

No banco PostgreSQL (tabela `avaliacao`), a leitura (`SELECT`) é pública ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para reputação e vitrine dos estabelecimentos, enquanto `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)) são restritos exclusivamente ao cliente que realizou o atendimento e criou o registro ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, subseção 3 e tabela RESUMO; Seção 3.F) A contradição entre exclusão física e [RNF-005](../requisitos/rnf-005-soft-delete.md) (e impacto na unicidade de [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)) está registrada em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

A escala de `nível de satisfação` conta com proposta explícita nos diagramas MER como `Estrelas (1 a 5)` (`nivel_satisfacao INT` no lógico), confirmada pelo contrato `LavaJatoController` (`nivelSatisfacao` inteiro de 1 a 5 em `POST .../avaliacoes`), aguardando validação formal em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md).[^diagrama-mer] [^contrato-lava-jato-controller] (localização: Modelo Conceitual e Lógico; `LavaJatoController` seção Avaliações)

**Contradições registradas:**
* O modelo lógico grafa a tabela como `avalicao` (erro tipográfico em vez de `avaliacao`) e nomeia as chaves estrangeiras em camelCase (`idCLIENTE`, `idSERVICO`) ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] (localização: Modelo Lógico)
* Nem o modelo conceitual nem o lógico nem o contrato REST (`GET`/`POST .../avaliacoes`) possuem vínculo direto com [Agendamento](./agendamento.md) (`id_agendamento`); o contrato retorna `409 Conflict` quando "cliente já avaliou esse serviço", contradizendo a unicidade por agendamento prevista em [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^diagrama-mer] [^contrato-lava-jato-controller] (localização: Modelo Conceitual e Lógico; `LavaJatoController` seção Avaliações)
* O endpoint `POST .../avaliacoes` permite envio sem token Bearer informando `clienteId` no corpo JSON, em conflito com [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).[^contrato-lava-jato-controller]

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da avaliação (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| nível de satisfação | Nota atribuída pelo cliente (`nivel_satisfacao INT` no lógico; `Estrelas (1 a 5)` no conceitual; 1 a 5 em `POST .../avaliacoes`; ver [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)).[^diagrama-mer] [^contrato-lava-jato-controller] | Sim | explicita |
| data de publicação | Data em que a avaliação foi registrada (`data DATE` no modelo lógico). | Sim | explicita |
| comentário | Texto livre opcional com observações do cliente (`comentario VARCHAR` no modelo lógico). | Não | explicita |

# Relacionamentos

* Um(a) Avaliação é publicada por [Cliente](./cliente.md) (cardinalidade: `0..N` para `1` via `idCLIENTE` no modelo lógico e `0..N` no conceitual).[^minimundo] [^regras-de-negocio] [^diagrama-mer] (localização: minimundo parágrafo 5; RN07; Modelo Conceitual e Lógico BRMW)
* Um(a) Avaliação refere-se a [Serviço](./servico.md) (cardinalidade: `0..N` para `1` via `idSERVICO` no modelo lógico e `0..N` no conceitual).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)
* Um(a) Avaliação vincula-se a um [Agendamento](./agendamento.md) concluído para controle de não duplicidade segundo [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) (cardinalidade: N para 1, com unicidade por par agendamento-serviço; ausente nos diagramas MER, ver [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^regras-de-negocio] [^diagrama-mer] (localização: RN07; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
