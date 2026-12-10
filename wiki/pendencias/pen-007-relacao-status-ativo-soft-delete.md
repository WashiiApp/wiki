---
type: Pendência
codigo: PEN-007
title: Relação entre status ativo e soft delete e bloqueio de inativos
description: Falta esclarecer se status ativo e soft delete são o mesmo mecanismo e se serviços ou lava-jatos inativos bloqueiam novos agendamentos.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: uc01, resource: /fontes/uc01-realizar-agendamento.md, title: Caso de Uso UC01 - Realizar Agendamento }
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
  - { id: uc10, resource: /fontes/uc10-consultar-disponibilidade.md, title: Caso de Uso UC10 - Consultar Disponibilidade }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

1. O campo `status ativo (true/false)` presente em [Usuário](../entidades/usuario.md), [Veículo](../entidades/veiculo.md) e [Serviço](../entidades/servico.md) é o próprio mecanismo de [soft delete](../glossario/soft-delete.md) exigido em [RNF-005](../requisitos/rnf-005-soft-delete.md), ou haverá coluna dedicada (ex.: `deleted_at`) separada do status de ativação/desativação de negócio?
2. [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) bloqueia agendamentos apenas para `Veículo` inativo. Serviços com `status ativo = false` ou Lava-jatos com `status ativo = false` também devem ser impedidos de receber novos agendamentos e ocultados nas pesquisas ([RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md))?

# Onde surgiu

* [RNF-005](../requisitos/rnf-005-soft-delete.md) — exige soft delete para preservar registros e históricos.
* [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-007](../requisitos/rf-007-dados-veiculo.md) e [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md) — definem `status ativo (true/false)`.
* [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) — diferencia explicitamente "status alterado para inativo" de "excluídos da conta".
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2 e Seção 3.A/3.B) — filtra `servico` por `ativo = true` na leitura pública, mas não aplica filtro análogo em `lava_jato` ([PEN-012](./pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md)) e habilita [Hard delete](../glossario/hard-delete.md) em cinco tabelas ([PEN-010](./pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).
* [UC-001](../casos-de-uso/uc-001-realizar-agendamento.md), [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md) e [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md) — exigem lava-jato com cadastro ativo e serviços ativos nas pré-condições de consulta/agendamento e confirmam que serviços inativos somem da pesquisa pública mas permanecem visíveis ao dono e no histórico.
* **Atualização parcial via contratos REST ([ClienteController](../fontes/contrato-cliente-controller.md), [AgendamentoController](../fontes/contrato-agendamento-controller.md) e [LavaJatoController](../fontes/contrato-lava-jato-controller.md)):**
  * `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` confirma explicitamente o mecanismo de soft delete marcando o veículo como inativo.
  * `POST /agendamentos` e `GET /lavajatos/{id}/horarios-disponiveis` bloqueiam serviços inativos.
  * Permanece em aberto se `DELETE /lavajatos/{id}` e `DELETE /lavajatos/{lavaJatoId}/servicos/{servicoId}` (que coexiste com `PATCH .../status`) fazem exclusão lógica ou física.

# Opções

1. Separar conceito de negócio (`ativo`: pausa temporária de veículo/serviço/conta) do conceito de persistência (`deleted_at` para soft delete de exclusões), e criar regras análogas à [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) para impedir agendamentos em serviços/lava-jatos inativos.
2. Usar um único campo booleano para ambos os propósitos, mantendo visível apenas o histórico de agendamentos vinculados.

# Impacto

Impacta diretamente a modelagem física no [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md), as políticas [RLS](../requisitos/rnf-002-seguranca-rls.md) e a consistência dos agendamentos e pesquisas.
