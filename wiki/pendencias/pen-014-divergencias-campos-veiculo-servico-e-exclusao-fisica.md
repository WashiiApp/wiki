---
type: Pendência
codigo: PEN-014
title: Divergências de campos obrigatórios, motivo de cancelamento e exclusão física de serviço nos casos de uso
description: Os casos de uso omitem marca/categoria no cadastro de veículo e descrição em serviço, introduzem motivo opcional de cancelamento e sugerem exclusão física de serviço em contraste com RNF-005 e seguranca.md.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc01, resource: /fontes/uc01-realizar-agendamento.md, title: Caso de Uso UC01 - Realizar Agendamento }
  - { id: uc05, resource: /fontes/uc05-gerenciar-veiculos.md, title: Caso de Uso UC05 - Gerenciar Veículos }
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
  - { id: uc13, resource: /fontes/uc13-gerenciar-status-agendamento.md, title: Caso de Uso UC13 - Gerenciar Status do Agendamento }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
---

# Pergunta

1. No cadastro de [Veículo](../entidades/veiculo.md), `marca` e `categoria` continuam obrigatórios conforme [RF-007](../requisitos/rf-007-dados-veiculo.md) e [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) (corrigindo a omissão de `marca` e `categoria` em [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) `FA01` e de `marca` em [UC-005](../casos-de-uso/uc-005-gerenciar-veiculos.md) passo 8)?
2. No cadastro de [Serviço](../entidades/servico.md), o campo `descrição` é obrigatório ([RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md)) ou opcional (já que [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md) `EX01` cita apenas `nome` e `categoria de serviço` como obrigatórios)?
3. Em [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md) `EX04`, o serviço pode ser excluído fisicamente quando não houver agendamentos vinculados, ou a exclusão física (`DELETE`) em `servico` é totalmente proibida conforme [RNF-005](../requisitos/rnf-005-soft-delete.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md) (`seguranca.md` não concede `GRANT DELETE` em `servico`)?
4. O `motivo do cancelamento` opcional mencionado em [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) (`FA01`) deve ser persistido como novo atributo da entidade [Agendamento](../entidades/agendamento.md) (e também suportado no cancelamento pelo cliente em [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md)), ou enviado apenas no corpo da [Notificação](../entidades/notificacao.md)?

# Onde surgiu

* [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md) (`FA01` passo 3) — cita formulário de veículo apenas com "(Placa, Modelo, Cor)".
* [UC-005](../casos-de-uso/uc-005-gerenciar-veiculos.md) (Seção 5 passo 8) — cita "placa, modelo, cor e categoria", omitindo `marca`.
* [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md) (`EX01` e `EX04`) — lista apenas nome/categoria como obrigatórios e trata tentativa de exclusão física condicionada a agendamentos ativos.
* [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) (`FA01` passo 2) — solicita opcionalmente um "motivo do cancelamento".
* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — confirmam `marca` e `id_categoria_veiculo` em [Veículo](../entidades/veiculo.md) e `descricao` em [Serviço](../entidades/servico.md), e não incluem `motivo_cancelamento` em [Agendamento](../entidades/agendamento.md).
* **Atualização via contratos REST ([ClienteController](../fontes/contrato-cliente-controller.md), [LavaJatoController](../fontes/contrato-lava-jato-controller.md) e [AgendamentoController](../fontes/contrato-agendamento-controller.md)):**
  * Itens 1 e 2: `VeiculoDTO` inclui `marca` e `categoria`, e os payloads de serviço (`POST`/`PUT .../servicos`) incluem `descricao`.
  * Item 3: `LavaJatoController` expõe tanto `DELETE /lavajatos/{lavaJatoId}/servicos/{servicoId}` quanto `PATCH .../status` (`{ "ativo": true }`), mantendo a dúvida sobre exclusão física vs. desativação.
  * Item 4: `PATCH /agendamentos/{agendamentoId}/cancelar` (sem corpo) e `PATCH /agendamentos/{agendamentoId}/status` (`{ "status": ... }`) **não** possuem campo de `motivo do cancelamento`.

# Opções

1. Manter `marca` e `categoria` obrigatórios em [Veículo](../entidades/veiculo.md), confirmar se `descrição` de [Serviço](../entidades/servico.md) é obrigatória ou opcional, vedar integralmente `DELETE` físico em `servico` (usando apenas desativação/`FA03`), e incluir `motivo do cancelamento` opcional em [Agendamento](../entidades/agendamento.md) (ou apenas na notificação).
2. Ajustar o modelo de dados e os privilégios de `seguranca.md` para refletir exatamente os campos e exclusões implícitos nos casos de uso.

# Impacto

Afeta a consistência dos formulários de cadastro, a validação de [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) (que exige `categoria` do veículo), a integridade histórica de [Serviço](../entidades/servico.md) ([PEN-010](./pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)) e o esquema físico de [Agendamento](../entidades/agendamento.md).
