---
type: Ator
title: Cliente
description: Usuário pessoa física que gerencia seus veículos, solicita agendamentos, avalia serviços e troca notificações na plataforma Washii.
tags: [ator, cliente]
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

O **Cliente** é um dos dois perfis de conta de [Usuário](../entidades/usuario.md) do sistema Washii.[^minimundo] (localização: parágrafo 2)

Representado no modelo conceitual pela entidade [Cliente](../entidades/cliente.md), interage com o sistema para:

* Cadastrar sua conta com dados básicos e nome completo ([RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md), [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md)).[^requisitos] (localização: tabela RF, linhas RF01, RF02, RF05)
* Cadastrar, atualizar e gerenciar seus [Veículos](../entidades/veiculo.md) ([RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md)).[^minimundo] (localização: parágrafo 4)
* Pesquisar estabelecimentos de [Lava-jato](./lava-jato.md) por localidade e proximidade, visualizar localização em mapas e traçar rotas ([RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)).[^requisitos] (localização: tabela RF, linhas RF20, RF23)
* Pesquisar [Serviços](../entidades/servico.md) por categoria e visualizar horários disponíveis ([RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md), [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md)).[^requisitos] (localização: tabela RF, linhas RF21, RF25)
* Solicitar e cancelar [Agendamentos](../entidades/agendamento.md), além de consultar seu histórico ([RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md), [RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 6; RN04)
* Avaliar serviços concluídos ([RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md), [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 5; RN07)
* Enviar e receber [Notificações](../entidades/notificacao.md) vinculadas a um agendamento ([RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md)).[^minimundo] (localização: parágrafo 7)

# Escopo de acesso e segurança

No banco de dados, o Cliente opera sob o papel `authenticated` (autenticado via Supabase Auth, [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)) e tem seu acesso delimitado por políticas RLS ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md)): gerencia apenas seu próprio registro de usuário/cliente, telefones, veículos e avaliações criadas por si, e acessa somente agendamentos e notificações vinculados aos seus veículos.[^seguranca] (localização: Seção 2, Nota de Arquitetura; Seção 3, módulos A, C, D, E e F)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
