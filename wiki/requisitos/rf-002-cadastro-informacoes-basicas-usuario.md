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
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve exigir que todo usuário cadastre informações básicas compostas por e-mail, senha, foto de perfil, status ativo (`true`/`false`), um ou mais telefones e endereço básico (cidade e estado).[^requisitos] [^minimundo] (localização: tabela RF, linha RF02; minimundo parágrafo 2)

# Critérios de aceitação

* O e-mail cadastrado não pode duplicar outro já existente no sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)).
* Pelo menos um telefone deve ser informado (na especificação inicial); contudo, os contratos REST (`AuthController`, `ClienteController`, `LavaJatoController`) não solicitam `fotoPerfil` nem `telefone` no cadastro inicial (`POST /auth/register/*`), validam `senha` entre 8 e 72 caracteres e `estado` em duas letras, e tratam `telefone` como string única apenas nas rotas de atualização de perfil ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-auth-controller] [^contrato-cliente-controller] [^contrato-lava-jato-controller]
* Dúvidas sobre valor padrão do status ativo constam em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).

# Rastreabilidade

* Regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md) e [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* Envolve a entidade [Usuário](../entidades/usuario.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
