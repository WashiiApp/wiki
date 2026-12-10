---
type: Caso de Uso
codigo: UC-017
codigo_original: UC17
title: Avaliar Serviço Realizado
description: Permite que um Cliente autenticado avalie com nota e comentário opcional um serviço efetivamente realizado em agendamento vinculado à sua conta.
tags: [caso-de-uso, avaliacao, cliente, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc17, resource: /fontes/uc17-avaliar-servico-realizado.md, title: Caso de Uso UC17 - Avaliar Serviço Realizado }
---

# Ator

* Principal: [Cliente](../atores/cliente.md)
* Secundários: [Lava-jato](../atores/lava-jato.md)

# Objetivo

Permitir que um [Cliente](../atores/cliente.md) registre uma [Avaliação](../entidades/avaliacao.md) (nota obrigatória e comentário opcional) para um [Serviço](../entidades/servico.md) efetivamente realizado, impedindo avaliações sobre agendamentos cancelados, pendentes ou ainda não concluídos e vedando duplicidade por atendimento.[^uc17] (localização: Seção 1 - Resumo)

# Pré-condições

* O cliente deve estar devidamente cadastrado e autenticado no sistema.
* O cliente deve possuir pelo menos um agendamento associado à sua conta.
* O agendamento deve possuir status denominado `"realizado"` na fonte (**divergência terminológica registrada:** as demais fontes usam `concluído`, ver [PEN-016](../pendencias/pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md) e [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)).
* O serviço avaliado deve estar vinculado ao cliente que está realizando a avaliação.[^uc17] (localização: Seção 3)

# Fluxo principal

1. O cliente acessa a área "Meus Agendamentos".
2. O sistema exibe os agendamentos vinculados ao cliente.
3. O cliente seleciona um agendamento com status `"realizado"`.
4. O sistema verifica se o agendamento atende às condições de elegibilidade ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).
5. O sistema exibe a opção "Avaliar Serviço".
6. O cliente seleciona a nota conforme a escala definida pelo sistema (escala em aberto em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)).
7. O cliente informa, opcionalmente, um comentário sobre o serviço realizado.
8. O cliente confirma o envio da avaliação.
9. O sistema valida os dados informados.
10. O sistema verifica novamente se o serviço possui status `"realizado"` e está apto a ser avaliado.
11. O sistema registra a avaliação vinculada ao agendamento, cliente, lava-jato e serviço.
12. O sistema atualiza os dados de avaliação do lava-jato e/ou serviço, quando aplicável.
13. O sistema exibe mensagem confirmando o registro da avaliação.[^uc17] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Avaliar serviço sem adicionar comentário):** O cliente informa apenas a nota e confirma; o sistema valida e registra a avaliação sem comentário, exibindo confirmação.[^uc17] (localização: Seção 6, FA01)
* **FA02 (Cancelar avaliação antes do envio):** Antes de enviar, o cliente cancela a operação; o sistema descarta os dados não enviados e retorna à tela do agendamento.[^uc17] (localização: Seção 6, FA02)

# Fluxos de exceção

* **EX01 (Serviço ainda não foi realizado):** Se o status for diferente de `"realizado"`, o sistema impede o registro, informa "Este serviço ainda não foi realizado e não pode ser avaliado." e retorna à lista.[^uc17] (localização: Seção 7, EX01)
* **EX02 (Agendamento cancelado):** Se o status for `cancelado`, o sistema impede a avaliação e informa que serviços cancelados não podem ser avaliados.[^uc17] (localização: Seção 7, EX02)
* **EX03 (Avaliação já realizada):** Se já existir avaliação vinculada ao serviço/agendamento pelo mesmo cliente, o sistema impede novo cadastro conforme [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md).[^uc17] (localização: Seção 7, EX03)
* **EX04 (Nota não informada):** Se o cliente tentar confirmar sem informar nota, o sistema impede o envio e solicita a nota.[^uc17] (localização: Seção 7, EX04)
* **EX05 (Dados da avaliação inválidos):** Se os dados violarem critérios de validação, o sistema impede o registro e indica correções.[^uc17] (localização: Seção 7, EX05)
* **EX06 (Serviço deixa de estar elegível durante o envio):** Se o estado do agendamento mudar enquanto o formulário estava aberto e deixar de ser `"realizado"`, a revalidação impede o registro e informa indisponibilidade.[^uc17] (localização: Seção 7, EX06)

# Pós-condições

* Uma nova [Avaliação](../entidades/avaliacao.md) é registrada no banco vinculada ao cliente, lava-jato, serviço e agendamento.
* A avaliação passa a compor a média de avaliações do estabelecimento e/ou serviço (escopo em aberto em [PEN-016](../pendencias/pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md)).
* O lava-jato pode ser notificado sobre a nova avaliação caso exista mecanismo configurado (frase condicional aberta em [PEN-016](../pendencias/pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md)).[^uc17] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md).
* Aplica [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md).
* Manipula as entidades [Avaliação](../entidades/avaliacao.md), [Agendamento](../entidades/agendamento.md), [Serviço](../entidades/servico.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).

[^uc17]: [Caso de Uso UC17 - Avaliar Serviço Realizado](../fontes/uc17-avaliar-servico-realizado.md)
