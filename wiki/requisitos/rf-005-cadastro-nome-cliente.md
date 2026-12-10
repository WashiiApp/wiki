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
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
---

# Descrição

O sistema deve exigir que os usuários do perfil [Cliente](../atores/cliente.md) cadastrem seu nome completo.[^requisitos] [^minimundo] (localização: tabela RF, linha RF05; minimundo parágrafo 4)

# Critérios de aceitação

* O campo `nome completo` deve ser preenchido no cadastro da conta do perfil Cliente (representado nos contratos REST e nos diagramas MER como nome e sobrenome separados — `nome`/`sobrenome` no registro e `primeiroNome`/`sobreNome` no perfil — além de exigir `cpf` de 11 dígitos único conforme [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md) e [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^contrato-auth-controller] [^contrato-cliente-controller] (localização: `AuthController` `POST /auth/register/cliente`; `ClienteController` seção Perfil)

# Rastreabilidade

* Envolve a entidade [Cliente](../entidades/cliente.md).
* Relacionado ao cadastro geral em [RF-001](./rf-001-cadastro-usuarios-perfis.md) e [RF-002](./rf-002-cadastro-informacoes-basicas-usuario.md), regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md) e [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
