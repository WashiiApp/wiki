---
type: Caso de Uso
codigo: UC-001
codigo_original: UC01
title: Realizar Agendamento
description: Permite que um Cliente selecione lava-jato, serviços, veículo e horário disponível para efetuar um agendamento no Washii.
tags: [caso-de-uso, agendamento, cliente, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc01, resource: /fontes/uc01-realizar-agendamento.md, title: Caso de Uso UC01 - Realizar Agendamento }
---

# Ator

* Principal: [Cliente](../atores/cliente.md)
* Secundários: [Lava-jato](../atores/lava-jato.md)

# Objetivo

Permitir que um [Cliente](../atores/cliente.md) selecione um estabelecimento, escolha os serviços desejados para o seu veículo e efetue um [Agendamento](../entidades/agendamento.md) no sistema Washii, respeitando disponibilidade, horários de expediente e capacidade simultânea do [Lava-jato](../atores/lava-jato.md).[^uc01] (localização: Seção 1 - Resumo)

# Pré-condições

* O cliente deve estar devidamente cadastrado e autenticado no sistema.[^uc01] (localização: Seção 3)
* O lava-jato escolhido deve possuir cadastro ativo, serviços configurados e dias de expediente cadastrados.[^uc01] (localização: Seção 3; reforça [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md))

# Fluxo principal

1. O cliente acessa a interface de pesquisa de estabelecimentos e busca por um lava-jato.
2. O sistema exibe a lista de lava-jatos disponíveis, que podem ser filtrados pelo cliente.
3. O cliente seleciona um lava-jato específico.
4. O sistema exibe os serviços oferecidos pelo lava-jato.
5. O cliente seleciona um ou mais serviços desejados.
6. O cliente seleciona o veículo correspondente da sua frota.
7. O sistema valida a compatibilidade do serviço com a categoria do veículo conforme [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md).
8. O cliente escolhe uma data e um horário disponíveis no expediente do estabelecimento.
9. O sistema calcula automaticamente o preço total e a duração total estimada do agendamento.
10. O sistema valida a disponibilidade do horário perante o expediente e verifica a capacidade de atendimento simultâneo do lava-jato conforme [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md).
11. O sistema registra o agendamento com status inicial `agendado`, aplicando o ciclo de vida definido em [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md).
12. O sistema gera e envia uma notificação automática para o lava-jato vinculada ao agendamento criado.
13. O sistema exibe uma mensagem de confirmação de sucesso para o cliente.[^uc01] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Cadastrar Veículo durante o Agendamento):** No passo 6, se o veículo desejado não estiver na lista, o cliente clica em "Cadastrar Novo Veículo", o sistema abre o formulário (informando Placa, Modelo e Cor na fonte), o cliente preenche e confirma, o sistema salva o veículo e retorna ao passo 6.[^uc01] (localização: Seção 6; divergência sobre omissão de `marca` e `categoria` em relação a [RF-007](../requisitos/rf-007-dados-veiculo.md) registrada em [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md))

# Fluxos de exceção

* **EX01 (Veículo incompatível com o serviço):** Nos passos 5 e 6, se o cliente selecionar serviço sem customização de preço/duração para a categoria do veículo, o sistema impede a seleção, exibe alerta e solicita alteração do serviço ou do veículo.[^uc01] (localização: Seção 7, EX01)
* **EX02 (Horário fica indisponível):** Se outro usuário reservar o mesmo horário antes da confirmação e a capacidade máxima for atingida, o sistema exibe o alerta "Este horário não está mais disponível" e retorna ao passo 8.[^uc01] (localização: Seção 7, EX02)
* **EX03 (Horário fora do expediente):** Nos passos 8/10, se o cliente tentar agendar fora do expediente cadastrado, o sistema impede a escolha e exibe alerta.[^uc01] (localização: Seção 7, EX03)
* **EX04 (Data ou horário retroativo):** Se o cliente tentar agendar em data ou horário que já passou, o sistema impede a seleção e exibe alerta conforme [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md).[^uc01] (localização: Seção 7, EX04)

# Pós-condições

* Um novo [Agendamento](../entidades/agendamento.md) é salvo no banco com status inicial `agendado`.
* O preço total e a duração total são calculados e salvos com base na categoria do veículo.
* Uma [Notificação](../entidades/notificacao.md) automática é disparada e enviada ao lava-jato correspondente (enriquece [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md)).
* A capacidade de atendimento simultâneo do lava-jato é atualizada naquele horário específico.[^uc01] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-011](../requisitos/rf-011-calculo-preco-duracao-agendamento.md), [RF-012](../requisitos/rf-012-status-inicial-agendamento.md), [RF-013](../requisitos/rf-013-validacao-capacidade-simultanea.md), [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md), [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md) (e aciona [UC-005](./uc-005-gerenciar-veiculos.md) / [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md) no `FA01`).
* Aplica [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md), [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md).
* Manipula as entidades [Agendamento](../entidades/agendamento.md), [Lava-jato](../entidades/lava-jato.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Veículo](../entidades/veiculo.md), [Dia de Expediente](../entidades/dia-de-expediente.md) e [Notificação](../entidades/notificacao.md).

[^uc01]: [Caso de Uso UC01 - Realizar Agendamento](../fontes/uc01-realizar-agendamento.md)
