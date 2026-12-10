---
type: Regra de Negócio
codigo: RN-012
title: Unicidade de Nome de Serviço, Categoria Mínima e Congelamento de Preço
description: Exige nome único de serviço por lava-jato, ao menos uma categoria de veículo configurada no cadastro do serviço e imutabilidade de preços em agendamentos já contratados.
tags: [regra-de-negocio, servico, customizacao, preco, unicidade]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Regra

Quando um [Lava-jato](../atores/lava-jato.md) cadastrar ou editar um [Serviço](../entidades/servico.md) em seu catálogo, então o sistema deve aplicar três restrições:[^uc06] (localização: UC06 Seção 5 passo 9; Seção 6 FA01; Seção 7 EX02 e EX03)

1. **Unicidade de nome no catálogo:** Não pode existir mais de um serviço com o mesmo nome cadastrado pelo mesmo lava-jato.[^uc06] (localização: Seção 7, EX03)
2. **Categoria mínima configurada:** O serviço só pode ser salvo se possuir ao menos uma [Customização de Serviço](../entidades/customizacao-servico.md) (preço e duração para pelo menos uma [categoria de veículo](../glossario/categoria-de-veiculo.md)), em complemento a [RN-002](./rn-002-customizacao-servicos-por-veiculo.md).[^uc06] (localização: Seção 5 passo 9; Seção 7, EX02)
3. **Congelamento de preço contratado:** Alterações de preço em um serviço existente não afetam [Agendamentos](../entidades/agendamento.md) já realizados, que mantêm o valor congelado no momento da contratação.[^uc06] (localização: Seção 6, FA01)

# Exceções

* Nenhuma exceção registrada na fonte original; contudo, no contrato REST `LavaJatoController`, enquanto `PUT .../servicos/{servicoId}` confirma a unicidade de nome por estabelecimento (`409 Conflict`), `POST .../servicos` cria o serviço apenas com `categoriaServicoId`, `nome` e `descricao`, deixando os preços/durações por categoria para chamadas posteriores em `POST .../precos` ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-lava-jato-controller] (localização: seção Serviços e Preços por categoria)

# Entidades afetadas

* [Serviço](../entidades/servico.md) — impõe unicidade de `nome` por estabelecimento.
* [Customização de Serviço](../entidades/customizacao-servico.md) — exige ao menos 1 registro válido no salvamento do serviço.
* [Agendamento](../entidades/agendamento.md) — preserva `preço total` histórico imutável após edições posteriores no catálogo.

# Rastreabilidade

* Rege [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md) e [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md).
* Aplicada em [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md).

[^uc06]: [Caso de Uso UC06 - Gerenciar Serviços](../fontes/uc06-gerenciar-servicos.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
