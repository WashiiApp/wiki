---
type: Requisito Funcional
codigo: RF-018
codigo_original: RF18
title: Avaliar serviços realizados
description: Os Clientes devem poder avaliar os serviços realizados informando nível de satisfação, data e comentário opcional.
tags: [requisito-funcional, avaliacao, cliente, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve permitir que os [Clientes](../atores/cliente.md) avaliem os [Serviços](../entidades/servico.md) realizados, informando nível de satisfação, data de publicação e, opcionalmente, um comentário.[^requisitos] [^minimundo] (localização: tabela RF, linha RF18; minimundo parágrafo 5)

# Critérios de aceitação

* Apenas clientes autenticados com agendamento `concluído` contendo o serviço podem avaliá-lo, sendo proibida duplicidade para o mesmo atendimento ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).
* O contrato `LavaJatoController` (`GET`/`POST`/`DELETE /lavajatos/{lavaJatoId}/servicos/{servicoId}/avaliacoes`) confirma a nota de 1 a 5 ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)), porém apresenta contradições ao aceitar requisição sem token informando `clienteId` no corpo ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)) e ao não vincular `agendamentoId` ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^contrato-lava-jato-controller] (localização: seção Avaliações)

# Rastreabilidade

* Regido por [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) e [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md).
* Envolve as entidades [Avaliação](../entidades/avaliacao.md), [Serviço](../entidades/servico.md), [Agendamento](../entidades/agendamento.md) e [Cliente](../entidades/cliente.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
