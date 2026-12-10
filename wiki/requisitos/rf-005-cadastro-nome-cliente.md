---
type: Requisito Funcional
codigo: RF-005
codigo_original: RF05
title: Cadastrar nome completo do cliente
description: Os usuários do tipo Cliente devem cadastrar seu nome completo.
tags: [requisito-funcional, cliente, cadastro]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---

# Descrição

O sistema deve exigir que os usuários do perfil [Cliente](../atores/cliente.md) cadastrem seu nome completo.[^requisitos] [^minimundo] (localização: tabela RF, linha RF05; minimundo parágrafo 4)

# Critérios de aceitação

* O campo `nome completo` deve ser preenchido no cadastro da conta do perfil Cliente.

# Rastreabilidade

* Envolve a entidade [Cliente](../entidades/cliente.md).
* Relacionado ao cadastro geral em [RF-001](./rf-001-cadastro-usuarios-perfis.md) e [RF-002](./rf-002-cadastro-informacoes-basicas-usuario.md). Sem regra de negócio específica associada além da unicidade de usuário em [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
