---
type: Caso de Uso
codigo: UC-015
codigo_original: UC15
title: Consultar Agendamentos do Dia
description: Permite que o Lava-jato consulte os agendamentos previstos para o dia ou outra data em ordem cronológica, com filtro por status e visualização de detalhes.
tags: [caso-de-uso, agendamento, consulta, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc15, resource: /fontes/uc15-consultar-agendamentos-do-dia.md, title: Caso de Uso UC15 - Consultar Agendamentos do Dia }
---

# Ator

* Principal: [Lava-jato](../atores/lava-jato.md)
* Secundários: Nenhum.[^uc15] (localização: Seção 2)

# Objetivo

Permitir que o [Lava-jato](../atores/lava-jato.md) consulte os [Agendamentos](../entidades/agendamento.md) previstos para o dia (ou outro período), organizados cronologicamente pelo horário de início, para apoio ao controle operacional dos atendimentos.[^uc15] (localização: Seção 1 - Resumo)

# Pré-condições

* O lava-jato deve estar devidamente cadastrado e autenticado no sistema.
* O lava-jato deve possuir acesso à área de gerenciamento de agendamentos.
* Devem existir ou poder ser consultados agendamentos vinculados ao lava-jato.[^uc15] (localização: Seção 3)

# Fluxo principal

1. O lava-jato acessa a área de Agendamentos do sistema.
2. O sistema identifica a data atual como período padrão da consulta.
3. O sistema busca no banco de dados os agendamentos vinculados ao lava-jato correspondentes ao dia consultado.
4. O sistema organiza os agendamentos em ordem cronológica crescente considerando o horário de início.
5. O sistema exibe a lista de agendamentos do dia contendo, no mínimo: horário de início, horário previsto para término, nome do cliente, veículo, placa do veículo, serviços contratados, valor total e status do agendamento.
6. O lava-jato pode selecionar um agendamento para visualizar seus detalhes.
7. O sistema apresenta os detalhes do agendamento selecionado.
8. O lava-jato encerra a consulta ou retorna à lista.[^uc15] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Consultar agendamentos de outra data):** O lava-jato seleciona uma data diferente da atual e o sistema busca e exibe os agendamentos da data em ordem cronológica crescente.[^uc15] (localização: Seção 6, FA01)
* **FA02 (Filtrar agendamentos por status):** O lava-jato seleciona um filtro de status dentre `Agendado`, `Concluído` e `Cancelado` (sem mencionar `em andamento`, reforçando [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)); o sistema filtra mantendo a ordenação cronológica.[^uc15] (localização: Seção 6, FA02)
* **FA03 (Consultar todos os agendamentos):** O lava-jato remove os filtros aplicados e o sistema exibe todos os agendamentos do período selecionado em ordem cronológica.[^uc15] (localização: Seção 6, FA03)
* **FA04 (Selecionar um agendamento):** O lava-jato seleciona um item da lista e o sistema exibe detalhes completos de cliente, veículo, serviços, horário, valor e status.[^uc15] (localização: Seção 6, FA04)

# Fluxos de exceção

* **EX01 (Nenhum agendamento encontrado):** Se nenhum agendamento corresponder aos critérios, o sistema exibe mensagem (ex.: "Nenhum agendamento encontrado para a data selecionada.") mantendo opções para alterar data ou remover filtros.[^uc15] (localização: Seção 7, EX01)
* **EX02 (Falha na consulta dos agendamentos):** Em caso de falha de comunicação ou indisponibilidade do serviço, o sistema não exibe dados incompletos, informa erro e oferece opção de tentar novamente.[^uc15] (localização: Seção 7, EX02)
* **EX03 (Agendamento não pertence ao lava-jato):** Se o lava-jato tentar acessar diretamente os detalhes de um agendamento não vinculado ao seu estabelecimento, o sistema impede o acesso conforme [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e informa que o agendamento não está disponível.[^uc15] (localização: Seção 7, EX03)

# Pós-condições

* O sistema exibe os agendamentos compatíveis com o período e filtros em ordem cronológica crescente.
* Nenhum dado do agendamento é alterado durante a consulta.[^uc15] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-017](../requisitos/rf-017-agendamentos-dia-corrente-lava-jato.md) e [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md).
* Aplica [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* Consulta as entidades [Agendamento](../entidades/agendamento.md), [Cliente](../entidades/cliente.md), [Veículo](../entidades/veiculo.md) e [Serviço](../entidades/servico.md).

[^uc15]: [Caso de Uso UC15 - Consultar Agendamentos do Dia](../fontes/uc15-consultar-agendamentos-do-dia.md)
