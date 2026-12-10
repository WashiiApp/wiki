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
---

# Regra

Quando um [Lava-jato](../entidades/lava-jato.md) for cadastrado, então o sistema deve validar matematicamente o formato do CNPJ e impedir o registro de duas contas diferentes com o mesmo CNPJ. Além disso, para qualquer conta de [Usuário](../entidades/usuario.md), o e-mail cadastrado deve ser único em todo o sistema.[^regras-de-negocio] (localização: RN06)

# Exceções

* Nenhuma exceção explícita nas fontes.

# Entidades afetadas

* [Lava-jato](../entidades/lava-jato.md) — valida formato e garante unicidade do atributo `CNPJ`.
* [Usuário](../entidades/usuario.md) — garante unicidade global do atributo `e-mail`.

# Rastreabilidade

* Rege [RF-001](../requisitos/rf-001-cadastro-usuarios-perfis.md), [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) e [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md).

[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
