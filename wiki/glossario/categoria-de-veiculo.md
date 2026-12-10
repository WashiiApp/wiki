---
type: Termo
title: Categoria de veículo
description: Classificação de porte/tipo de veículo que determina preços e durações customizadas dos serviços.
tags: [glossario, veiculo, categoria]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Classificação obrigatória de cada [Veículo](../entidades/veiculo.md) e chave para a [Customização de Serviço](../entidades/customizacao-servico.md). Os valores explicitados nas fontes são: `moto`, `carro`, `pickup`, `caminhão`, `van` e `SUV`.[^minimundo] [^requisitos] (localização: minimundo parágrafo 4; tabela RF, linha RF07)

No banco PostgreSQL, é representada pela tabela de domínio/estática `categoria_veiculo`, com acesso exclusivo de leitura (`SELECT`) para `anon` e `authenticated`.[^seguranca] (localização: Seção 2, subseções ANON, AUTHENTICATED e tabela RESUMO)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
