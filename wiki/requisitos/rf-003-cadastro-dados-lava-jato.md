---
type: Requisito Funcional
codigo: RF-003
codigo_original: RF03
title: Cadastrar dados específicos de lava-jato
description: Os estabelecimentos do tipo Lava-jato devem cadastrar CNPJ, razão social, nome fantasia, capacidade simultânea, endereço completo e coordenadas.
tags: [requisito-funcional, lava-jato, cadastro]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve permitir e exigir que os estabelecimentos do perfil [Lava-jato](../atores/lava-jato.md) cadastrem dados específicos: CNPJ, razão social, nome fantasia, [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md), endereço completo (logradouro, número, bairro, CEP) e coordenadas geográficas (latitude e longitude).[^requisitos] [^minimundo] (localização: tabela RF, linha RF03; minimundo parágrafo 3)

# Critérios de aceitação

* O CNPJ deve ser validado matematicamente e não pode se repetir em duas contas diferentes ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)).
* O contrato `POST /auth/register/lava-jato` confirma a exigência de `razaoSocial`, `nomeFantasia`, `fluxoSimultaneo`, `cnpj`, endereço completo com `cep` e `coordenadas` (`latitude`, `longitude`), além de consulta e atualização via `GET`/`PUT /lavajatos/{id}` e `DELETE /lavajatos/{id}` ([RF-028](./rf-028-atualizacao-cadastral-foto-perfil-conta.md)).[^contrato-auth-controller] [^contrato-lava-jato-controller] (localização: `AuthController` `POST /auth/register/lava-jato`; `LavaJatoController` seção Cadastro e busca)

# Rastreabilidade

* Regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md) e [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* Envolve a entidade [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
