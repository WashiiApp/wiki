---
type: Requisito Funcional
codigo: RF-025
codigo_original: RF25
title: Exibir apenas horários disponíveis do lava-jato
description: O sistema deve exibir ao cliente apenas os horários disponíveis de um lava-jato específico.
tags: [requisito-funcional, agendamento, disponibilidade, horario]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: estrategia-cache-aside, resource: /fontes/estrategia-cache-aside.md, title: Estratégia de Cache Aside }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve exibir ao [Cliente](../atores/cliente.md) apenas os horários disponíveis de um [Lava-jato](../entidades/lava-jato.md) específico.[^requisitos] (localização: tabela RF, linha RF25)

# Critérios de aceitação

* Apenas horários dentro dos [Dias de Expediente](../entidades/dia-de-expediente.md) do estabelecimento podem ser exibidos ([RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md)).
* Horários cuja ocupação por atendimentos ativos atinja ou ultrapasse a capacidade simultânea devem ser ocultados ou bloqueados ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).
* A granularidade dos horários e o tratamento da duração total dos serviços estão pendentes em [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md).
* O contrato `GET /lavajatos/{id}/horarios-disponiveis` confirma o acesso público (inclusive sem token, esclarecendo [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md)), exige `servicoIds` e `categoriaVeiculoId` (com `data` opcional assumindo hoje), rejeita datas passadas ([RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md)), serviços duplicados, inativos ou sem preço para a categoria ([RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md)), e retorna `duracaoTotalMinutos` e a lista `horariosDisponiveis`.[^contrato-lava-jato-controller] (localização: seção Horários disponíveis)
* Para desempenho de consulta em tempo real, os horários disponíveis utilizam o cache dinâmico `HorarioDisponivelRedisService` ([RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md)) com [TTL](../glossario/ttl.md) curto e invalidação passiva imediata a cada novo agendamento;[^estrategia-cache-aside] (localização: Atividades realizadas, itens 1 e 3) regras completas de invalidação cruzada e valor do TTL constam em [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md).

# Rastreabilidade

* Regido por [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md) e [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* Envolve as entidades [Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Categoria de Veículo](../entidades/categoria-veiculo.md) e [Agendamento](../entidades/agendamento.md), e apoia-se em [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^estrategia-cache-aside]: [Estratégia de Cache Aside do sistema Washii](../fontes/estrategia-cache-aside.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
