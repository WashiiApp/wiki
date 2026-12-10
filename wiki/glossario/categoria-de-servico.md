---
type: Termo
title: Categoria de serviço
description: Classificação funcional de um serviço oferecido pelo lava-jato, usada no cadastro e na pesquisa por clientes.
tags: [glossario, servico, categoria]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Agrupamento de um [Serviço](../entidades/servico.md) utilizado tanto no cadastro pelo [Lava-jato](../atores/lava-jato.md) ([RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md)) quanto na pesquisa pelo [Cliente](../atores/cliente.md) ([RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md)).[^minimundo] [^requisitos] (localização: minimundo parágrafo 5; tabela RF, linhas RF08 e RF21)

As fontes citam como exemplos `lavagem`, `polimento` e `higienização`, seguidos de `"etc."`, deixando em aberto o conjunto completo de categorias em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md). No banco PostgreSQL, é representada pela tabela de domínio/estática `categoria_servico`, com acesso exclusivo de leitura (`SELECT`) para `anon` e `authenticated`.[^seguranca] (localização: Seção 2, subseções ANON, AUTHENTICATED e tabela RESUMO)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
