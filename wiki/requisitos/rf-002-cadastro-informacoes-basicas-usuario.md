---
type: Requisito Funcional
codigo: RF-002
codigo_original: RF02
title: Cadastrar informações básicas de usuário
description: Todo usuário deve cadastrar e-mail, senha, foto de perfil, status ativo, um ou mais telefones e endereço básico.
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

O sistema deve exigir que todo usuário cadastre informações básicas compostas por e-mail, senha, foto de perfil, status ativo (`true`/`false`), um ou mais telefones e endereço básico (cidade e estado).[^requisitos] [^minimundo] (localização: tabela RF, linha RF02; minimundo parágrafo 2)

# Critérios de aceitação

* O e-mail cadastrado não pode duplicar outro já existente no sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)).
* Pelo menos um telefone deve ser informado.
* Dúvidas sobre obrigatoriedade da foto de perfil no cadastro inicial e valor padrão do status ativo constam em [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md) e [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Rastreabilidade

* Regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md).
* Envolve a entidade [Usuário](../entidades/usuario.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
