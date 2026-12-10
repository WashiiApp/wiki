---
type: Regra de Negócio
codigo: RN-014
title: Consistência de Serviços, Expediente e Limites de Busca
description: Exige serviços ativos e sem duplicidade de um mesmo lava-jato nos agendamentos e disponibilidade, término posterior ao início no expediente e limites válidos de busca.
tags: [regra-de-negocio, agendamento, servico, expediente, busca]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Regra

Quando um usuário cadastrar expediente ou consultar/solicitar agendamentos e buscas na API, então o sistema deve impor as seguintes restrições de consistência:[^contrato-agendamento-controller] [^contrato-lava-jato-controller]

1. **Integridade da lista de serviços:** Tanto na consulta de horários disponíveis (`GET /lavajatos/{id}/horarios-disponiveis`) quanto na criação de [Agendamento](../entidades/agendamento.md) (`POST /agendamentos`), deve ser informado ao menos um serviço, sem IDs duplicados; todos os serviços devem estar ativos (`ativo = true`), pertencer ao mesmo [Lava-jato](../entidades/lava-jato.md) informado e resultar em duração total válida.[^contrato-agendamento-controller] [^contrato-lava-jato-controller] (localização: `AgendamentoController` `POST /agendamentos`; `LavaJatoController` `GET /lavajatos/{id}/horarios-disponiveis`)
2. **Consistência do expediente:** No cadastro e atualização de [Dias de Expediente](../entidades/dia-de-expediente.md), o `horarioTermino` deve ser estritamente posterior ao `horarioInicio`.[^contrato-lava-jato-controller] (localização: seção Expediente, `POST /lavajatos/{id}/expedientes`)
3. **Limites de busca e paginação:** Na busca de lava-jatos próximos (`GET /lavajatos/proximos`), `raioKm` deve ser maior que zero e não ultrapassar 100 km (padrão 10 km) e `limite` deve estar entre 1 e 100 estabelecimentos (padrão 20); nas consultas paginadas de agendamentos (`GET /agendamentos`), `size` tem máximo de 100 itens (padrão 20) e `dataInicio` não pode ser posterior a `dataFim`.[^contrato-agendamento-controller] [^contrato-lava-jato-controller] (localização: `LavaJatoController` `GET /lavajatos/proximos`; `AgendamentoController` `GET /agendamentos`)

# Exceções

* A consulta de notificações (`GET /notificacoes/...`) aceita `size < 1` ajustando para o padrão de 20 itens (máximo 100) e `page < 0` ajustando para 0, retornando lista completa quando ambos são omitidos.

# Entidades afetadas

* [Agendamento](../entidades/agendamento.md) — exige ao menos um serviço ativo e não duplicado do mesmo lava-jato.
* [Serviço](../entidades/servico.md) — serviços inativos ou de outro estabelecimento são bloqueados na consulta e no agendamento.
* [Dia de Expediente](../entidades/dia-de-expediente.md) — exige `horarioTermino > horarioInicio`.
* [Lava-jato](../entidades/lava-jato.md) — restrições de raio e limite na busca por proximidade.

# Rastreabilidade

* Rege [RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md), [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).
* Complementa [RN-002](./rn-002-customizacao-servicos-por-veiculo.md), [RN-003](./rn-003-restricao-horario-expediente.md) e [RN-011](./rn-011-vedacao-agendamento-retroativo.md).

[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
