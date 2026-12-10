---
type: Regra de Negócio
codigo: RN-006
codigo_original: RN06
title: Unicidade e Validação de Estabelecimento
description: Exige validação matemática e unicidade do CNPJ de lava-jatos e unicidade global do e-mail para todos os usuários.
tags: [regra-de-negocio, usuario, lava-jato, validacao, unicidade]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Regra

Quando um [Lava-jato](../entidades/lava-jato.md) for cadastrado, então o sistema deve validar matematicamente o formato do CNPJ e impedir o registro de duas contas diferentes com o mesmo CNPJ. Além disso, para qualquer conta de [Usuário](../entidades/usuario.md), o e-mail cadastrado deve ser único em todo o sistema.[^regras-de-negocio] (localização: RN06) O contrato `AuthController` confirma o retorno `409 Conflict` para e-mail ou CNPJ já cadastrados em `POST /auth/register/lava-jato` e `POST /auth/register/cliente` (que aplica unicidade análoga ao CPF em [RN-013](./rn-013-validacao-unicidade-cpf-padroes-cadastrais.md)), e `LavaJatoController` retorna `409 Conflict` em violações de integridade no `PUT /lavajatos/{id}`.[^contrato-auth-controller] [^contrato-lava-jato-controller] (localização: `AuthController` Cadastro e Autenticação; `LavaJatoController` `PUT /lavajatos/{id}`)

# Exceções

* Nenhuma exceção explícita nas fontes.

# Entidades afetadas

* [Lava-jato](../entidades/lava-jato.md) — valida formato e garante unicidade do atributo `CNPJ`.
* [Usuário](../entidades/usuario.md) — garante unicidade global do atributo `e-mail`.

# Rastreabilidade

* Rege [RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md), [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) e [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
