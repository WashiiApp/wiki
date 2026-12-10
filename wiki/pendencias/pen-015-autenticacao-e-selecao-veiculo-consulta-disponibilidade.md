---
type: Pendência
codigo: PEN-015
title: Autenticação obrigatória e seleção de veículo na consulta de disponibilidade (UC10)
description: UC10 exige cliente autenticado em contraste com o acesso público de disponibilidade em seguranca.md e calcula duração dos serviços sem especificar a seleção prévia da categoria do veículo.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc10, resource: /fontes/uc10-consultar-disponibilidade.md, title: Caso de Uso UC10 - Consultar Disponibilidade }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

1. A consulta de disponibilidade ([UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md), [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md)) é restrita a [Clientes](../atores/cliente.md) autenticados (como exige a Pré-condição 1 de `UC10`), ou também pode ser realizada por [Visitantes](../atores/visitante.md) não autenticados (`anon`, conforme [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) e `seguranca.md`, que liberam `SELECT` público em `disponibilidade`, `servico` e `categoria_veiculo_servico`)? Note que calcular horários livres reais também exige consultar `agendamento` (que não tem acesso `anon` direto).
2. Como o sistema calcula a duração total estimada no passo 4 de [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md) sem selecionar previamente o [Veículo](../entidades/veiculo.md) ou a [categoria de veículo](../glossario/categoria-de-veiculo.md), dado que a duração varia por categoria segundo [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md) e [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)?

# Onde surgiu

* [UC-010](../casos-de-uso/uc-010-consultar-disponibilidade.md) (Seção 3 pré-condição 1 e Seção 5 passos 3 e 4) — exige cliente cadastrado e autenticado, e passa direto da seleção de serviços ao cálculo de duração total sem escolher veículo/categoria.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2, subseção ANON e tabela RESUMO; Seção 3.B) — concede `SELECT` público (`anon`) em `disponibilidade` e `categoria_veiculo_servico`, mas bloqueia `anon` em `agendamento`.
* [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) e [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md) — condicionam duração do serviço à categoria do veículo.
* **Evidência nos contratos REST ([LavaJatoController](../fontes/contrato-lava-jato-controller.md)):** `GET /lavajatos/{id}/horarios-disponiveis` confirma acesso público (sem necessidade de autenticação) e exige o parâmetro `categoriaVeiculoId` (UUID) junto com `servicoIds`, respondendo na API às duas questões desta pendência (aguardando apenas alinhamento formal com `UC10`).

# Opções

1. Exigir a seleção prévia do veículo (ou categoria de veículo, se permitido a visitantes) antes do passo 4 de `UC10`, e esclarecer se visitantes consultam apenas a grade de expediente (`disponibilidade`) enquanto a disponibilidade real descontando `agendamento` é exposta somente a clientes autenticados (ou via endpoint/função segura no backend).
2. Restringir `UC10` integralmente a clientes autenticados (selecionando um veículo da frota) e documentar que o `SELECT` de `anon` em `disponibilidade` serve apenas para exibir os horários de funcionamento na vitrine do estabelecimento.

# Impacto

Impacta o fluxo de navegação antes do agendamento ([UC-001](../casos-de-uso/uc-001-realizar-agendamento.md)), o algoritmo de cálculo de slots ([PEN-002](./pen-002-sobreposicao-horarios-expediente.md)) e o modelo de segurança para usuários `anon` ([RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)).
