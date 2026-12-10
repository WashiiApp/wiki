---
type: Caso de Uso
codigo: UC-010
codigo_original: UC10
title: Consultar Disponibilidade
description: Permite que um Cliente consulte dias e horários disponíveis em um lava-jato considerando expediente, duração total dos serviços, ocupação e capacidade simultânea.
tags: [caso-de-uso, disponibilidade, agendamento, horario]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc10, resource: /fontes/uc10-consultar-disponibilidade.md, title: Caso de Uso UC10 - Consultar Disponibilidade }
---

# Ator

* Principal: [Cliente](../atores/cliente.md)
* Secundários: [Lava-jato](../atores/lava-jato.md)

# Objetivo

Permitir que um [Cliente](../atores/cliente.md) consulte os dias e horários disponíveis para realizar um ou mais serviços em um [Lava-jato](../atores/lava-jato.md), considerando o expediente, a duração total dos serviços selecionados, os horários já ocupados e a [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md).[^uc10] (localização: Seção 1 - Resumo)

# Pré-condições

* O cliente deve estar devidamente cadastrado e autenticado no sistema (**contradição registrada:** `seguranca.md` libera leitura pública de disponibilidade para `anon`, ver [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md)).
* O lava-jato consultado deve possuir cadastro ativo (reforça [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)).
* O lava-jato deve possuir dias e horários de expediente cadastrados e serviços ativos com duração configurada.
* O cliente deve ter selecionado pelo menos um serviço para realizar a consulta.[^uc10] (localização: Seção 3)

# Fluxo principal

1. O cliente acessa a opção de agendamento de um lava-jato.
2. O sistema identifica o lava-jato selecionado.
3. O cliente seleciona um ou mais serviços que deseja realizar.
4. O sistema calcula a duração total estimada dos serviços selecionados (lacuna sobre seleção prévia de veículo/categoria registrada em [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md)).
5. O cliente informa ou seleciona a data desejada para o atendimento.
6. O sistema consulta o expediente do lava-jato para a data selecionada.
7. O sistema identifica os horários já ocupados por outros agendamentos.
8. O sistema verifica a capacidade de atendimento simultâneo do lava-jato em cada intervalo de horário.
9. O sistema verifica se existe tempo suficiente dentro do expediente para executar os serviços selecionados.
10. O sistema elimina horários fora do expediente, ocupados ou que ultrapassem a capacidade simultânea.
11. O sistema apresenta ao cliente os horários disponíveis para a data selecionada.
12. O cliente pode selecionar um dos horários apresentados e prosseguir com o agendamento ([UC-001](./uc-001-realizar-agendamento.md)).[^uc10] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Consulta para outra data):** Após ver os horários de uma data, o cliente escolhe outra data e o sistema refaz a consulta considerando expediente, agendamentos e capacidade da nova data.[^uc10] (localização: Seção 6, FA01)
* **FA02 (Alteração dos serviços selecionados):** O cliente adiciona ou remove um serviço; o sistema recalcula a duração total e refaz a verificação de disponibilidade para a nova duração.[^uc10] (localização: Seção 6, FA02)
* **FA03 (Consulta sem horários disponíveis):** Se não houver horários disponíveis para a data selecionada, o sistema informa ao cliente e permite escolher outra data ou alterar serviços.[^uc10] (localização: Seção 6, FA03)

# Fluxos de exceção

* **EX01 (Data fora do expediente):** Se o lava-jato não possuir expediente na data selecionada, o sistema não exibe horários e informa "O estabelecimento não possui expediente nesta data."[^uc10] (localização: Seção 7, EX01)
* **EX02 (Serviço ultrapassa o horário de expediente):** Se a duração total dos serviços ultrapassar o horário de encerramento do expediente, o sistema não disponibiliza esse horário (esclarece parcialmente [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md)).[^uc10] (localização: Seção 7, EX02)
* **EX03 (Capacidade simultânea atingida):** Se os atendimentos simultâneos no intervalo atingirem a capacidade máxima, o horário é considerado indisponível e ocultado.[^uc10] (localização: Seção 7, EX03)
* **EX04 (Horário parcialmente ocupado):** Se a capacidade disponível for insuficiente em qualquer parte do intervalo completo exigido pela duração total, o sistema considera o horário indisponível e exibe somente horários com capacidade suficiente durante todo o intervalo (esclarece parcialmente [PEN-002](../pendencias/pen-002-sobreposicao-horarios-expediente.md)).[^uc10] (localização: Seção 7, EX04)
* **EX05 (Data ou horário retroativo):** Se o período solicitado for anterior ao momento atual, o sistema impede a seleção e informa "Não é possível consultar ou agendar horários anteriores ao momento atual." ([RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md)).[^uc10] (localização: Seção 7, EX05)
* **EX06 (Alteração da disponibilidade durante a consulta):** Se outro cliente agendar enquanto a tela está aberta, ao tentar selecionar o horário o sistema revalida, informa "Este horário não está mais disponível." e atualiza os horários disponíveis.[^uc10] (localização: Seção 7, EX06)

# Pós-condições

* O sistema apresenta apenas os horários que respeitam expediente, duração total, ocupação existente e capacidade simultânea.
* Nenhum agendamento é criado apenas pela consulta de disponibilidade.[^uc10] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md) e [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md).
* Aplica [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) e [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md).
* Manipula as entidades [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Agendamento](../entidades/agendamento.md) e [Lava-jato](../entidades/lava-jato.md).

[^uc10]: [Caso de Uso UC10 - Consultar Disponibilidade](../fontes/uc10-consultar-disponibilidade.md)
