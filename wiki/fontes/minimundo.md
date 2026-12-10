---
type: Fonte
title: Minimundo do sistema Washii
description: Descrição narrativa do domínio, atores, entidades, relacionamentos e regras principais do sistema Washii.
categoria: minimundo
arquivo_original: raw/minimundo.md
tags: [fonte, minimundo, dominio]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/minimundo.md).

# Resumo

O documento apresenta o **Washii**, um sistema web integrado e online para gerenciamento de agendamentos em lava-jatos (parágrafo 1). Define:

* **Perfis de usuário**: contas classificadas em [Cliente](../atores/cliente.md) ou [Lava-jato](../atores/lava-jato.md), compartilhando dados básicos de [Usuário](../entidades/usuario.md) (parágrafo 2).
* **Estabelecimentos**: dados cadastrais, capacidade de atendimento simultâneo, endereço completo com geolocalização e [Dias de Expediente](../entidades/dia-de-expediente.md) do [Lava-jato](../entidades/lava-jato.md) (parágrafo 3).
* **Clientes e veículos**: nome completo do [Cliente](../entidades/cliente.md) e gerenciamento de um ou mais [Veículos](../entidades/veiculo.md) com categoria e status ativo (parágrafo 4).
* **Serviços e avaliações**: oferta de [Serviços](../entidades/servico.md) com [Customização de Serviço](../entidades/customizacao-servico.md) (preço e duração por categoria de veículo) e [Avaliações](../entidades/avaliacao.md) por clientes (parágrafo 5).
* **Agendamentos**: solicitação de [Agendamentos](../entidades/agendamento.md) associando um veículo e um ou mais serviços, com cálculo de preço e duração totais, status e restrição de [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) (parágrafo 6).
* **Notificações**: disparo de [Notificações](../entidades/notificacao.md) vinculadas a um agendamento específico, trocadas entre cliente e lava-jato (parágrafo 7).
