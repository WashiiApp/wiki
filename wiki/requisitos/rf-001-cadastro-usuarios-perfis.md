---
type: Requisito Funcional
codigo: RF-001
codigo_original: RF01
title: Permitir cadastro de usuários por perfil
description: O sistema deve permitir o cadastro de usuários diferenciando os perfis Cliente e Lava-jato.
tags: [requisito-funcional, usuario, cadastro]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve permitir o cadastro de usuários diferenciando dois perfis: [Cliente](../atores/cliente.md) e [Lava-jato](../atores/lava-jato.md).[^requisitos] [^minimundo] (localização: tabela RF, linha RF01; minimundo parágrafo 2)

# Critérios de aceitação

* O cadastro deve associar a conta a exatamente um dos dois perfis (`Cliente` ou `Lava-jato`).
* O e-mail informado deve ser único em todo o sistema conforme [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md).

# Rastreabilidade

* Regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md).
* Envolve a entidade [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
