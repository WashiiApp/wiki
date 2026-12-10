---
type: Fonte
title: Requisitos do sistema Washii
description: Especificação de 25 Requisitos Funcionais (RF01 a RF25) e 5 Requisitos Não Funcionais (RNF01 a RNF05) do sistema Washii.
categoria: requisitos
arquivo_original: raw/requisitos.md
tags: [fonte, requisitos, rf, rnf]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/requisitos.md).

# Resumo

O documento especifica 25 requisitos funcionais e 5 requisitos não funcionais:

## Requisitos Funcionais

* Cadastros e contas: [RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md) a [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md).
* Veículos e serviços: [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md) a [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md).
* Agendamentos e acompanhamento: [RF-010](../requisitos/rf-010-solicitacao-agendamento.md) a [RF-017](../requisitos/rf-017-agendamentos-dia-corrente-lava-jato.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).
* Avaliações e notificações: [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md) e [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md).
* Pesquisas, mapas e relatórios: [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md) a [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md).

## Requisitos Não Funcionais

* Stack e arquitetura: [RNF-001](../requisitos/rnf-001-backend-spring-boot.md), [RNF-003](../requisitos/rnf-003-banco-postgresql.md) e [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md).
* Segurança e persistência: [RNF-002](../requisitos/rnf-002-seguranca-rls.md) e [RNF-005](../requisitos/rnf-005-soft-delete.md).
