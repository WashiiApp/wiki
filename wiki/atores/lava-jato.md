---
type: Ator
title: Lava-jato
description: Usuário estabelecimento prestador de serviços automotivos que gerencia expediente, serviços, capacidade simultânea e agendamentos no Washii.
tags: [ator, lava-jato, estabelecimento]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Papel no sistema

O **Lava-jato** é um dos dois perfis de conta de [Usuário](../entidades/usuario.md) do sistema Washii, representando o estabelecimento prestador de serviços.[^minimundo] (localização: parágrafos 2 e 3)

Representado no modelo conceitual pela entidade [Lava-jato](../entidades/lava-jato.md), interage com o sistema para:

* Cadastrar sua conta com dados básicos e dados específicos do estabelecimento, incluindo CNPJ, endereço completo e [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md) ([RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md), [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md), [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)).[^requisitos] [^regras-de-negocio] (localização: tabela RF, linhas RF01, RF03; RN06)
* Cadastrar seus [Dias de Expediente](../entidades/dia-de-expediente.md) ([RF-004](../requisitos/rf-004-cadastro-dias-expediente.md)).[^minimundo] (localização: parágrafo 3)
* Cadastrar, atualizar e gerenciar seus [Serviços](../entidades/servico.md) e suas [Customizações de Serviço](../entidades/customizacao-servico.md) por categoria de veículo ([RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md)).[^minimundo] (localização: parágrafo 5)
* Visualizar agendamentos do dia corrente, pesquisar por placa, consultar histórico, alterar status de [Agendamentos](../entidades/agendamento.md) e acessar o painel gerencial de relatórios operacionais ([RF-015](../requisitos/rf-015-alteracao-status-agendamento-lava-jato.md), [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md), [RF-017](../requisitos/rf-017-agendamentos-dia-corrente-lava-jato.md), [RF-022](../requisitos/rf-022-pesquisa-agendamento-placa.md), [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md)).[^requisitos] [^regras-de-negocio] (localização: tabela RF, linhas RF15-RF17, RF22, RF24; RN04)
* Enviar e receber [Notificações](../entidades/notificacao.md) vinculadas a um agendamento ([RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md)).[^minimundo] (localização: parágrafo 7)

# Escopo de acesso e segurança

No banco de dados, o Lava-jato opera sob o papel `authenticated` (autenticado via Supabase Auth, [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)) e tem seu acesso delimitado por políticas RLS ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)): gerencia exclusivamente seu próprio registro de usuário/estabelecimento, telefones, serviços, disponibilidades e customizações de preço/duração, e acessa apenas agendamentos e notificações destinados aos seus serviços.[^seguranca] (localização: Seção 2, Nota de Arquitetura; Seção 3, módulos A, B, D e E)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
