---
type: Fonte
title: Contrato de API - AgendamentoController
description: Especificação dos endpoints REST para criação, consulta, filtragem, cancelamento e atualização de status dos agendamentos.
categoria: outro
arquivo_original: raw/contrato-agendamento-controller.md
tags: [fonte, contrato-api, agendamento, status, cancelamento]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-agendamento-controller.md).

# Resumo

O documento especifica o contrato REST do `AGENDAMENTO_CONTROLLER`, cujas rotas exigem `Authorization: Bearer <token>`, utilizam o usuário autenticado como identidade e padronizam erros com `StandardError`:

* **Criação (`POST /agendamentos`):** recebe `AgendamentoRequest` (`lavaJatoId`, `veiculoId`, `data`, `hora`, `servicoIds`) e retorna `201 Created` com `AgendamentoCriadoResponse` (`id`, `veiculoId`, `data`, `hora`, `precoTotal`, `duracaoTotal`, `status: "AGENDADO"`). Valida titularidade do veículo, data/hora futuras, ao menos um serviço, ausência de serviços duplicados, serviço ativo pertencente ao lava-jato com preço para a categoria do veículo, duração total válida e disponibilidade/capacidade simultânea (`409 Conflict`).
* **Consultas (`GET /agendamentos/{agendamentoId}` e `GET /agendamentos`):** retornam os detalhes ou página Spring (padrão `page=0`, `size=20`, máximo 100) ordenada crescentemente por data, hora e ID, com filtros opcionais `placaVeiculo`, `status` (`AGENDADO`, `CANCELADO` ou `CONCLUIDO`), `dataInicio`, `dataFim` e `categoriaVeiculoId`.
* **Alteração de estado:** `PATCH /agendamentos/{agendamentoId}/cancelar` (sem corpo; exclusivo do cliente quando `AGENDADO`) e `PATCH /agendamentos/{agendamentoId}/status` (exclusivo do lava-jato; aceita `CANCELADO` ou `CONCLUIDO`, rejeitando `AGENDADO` e retornando `409` em transições inválidas ou conflito concorrente).

# Páginas criadas ou enriquecidas

* **Entidades:** [Agendamento](../entidades/agendamento.md), [Veículo](../entidades/veiculo.md), [Serviço](../entidades/servico.md), [Lava-jato](../entidades/lava-jato.md).
* **Requisitos:** [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md), [RF-012](../requisitos/rf-012-status-inicial-agendamento.md), [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md), [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md), [RF-017](../requisitos/rf-017-agendamentos-dia-corrente-lava-jato.md), [RF-022](../requisitos/rf-022-pesquisa-agendamento-placa.md).
* **Regras de Negócio:** [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md), [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md), [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* **Pendências:** [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md), [PEN-008](../pendencias/pen-008-politica-cancelamento-tempo-real.md), [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md), [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
