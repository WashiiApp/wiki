---
type: Requisito Funcional
codigo: RF-028
title: Atualizar dados cadastrais, foto de perfil e conta
description: Clientes e Lava-jatos devem poder consultar e atualizar seus dados cadastrais e enviar foto de perfil, além de o Lava-jato poder excluir sua conta.
tags: [requisito-funcional, cadastro, perfil, foto, atualizacao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Descrição

O sistema deve permitir que [Clientes](../atores/cliente.md) consultem (`GET /clientes/{id}`) e atualizem seus dados cadastrais (`PUT /clientes/{id}`), que [Lava-jatos](../atores/lava-jato.md) atualizem (`PUT /lavajatos/{id}`) ou removam sua conta (`DELETE /lavajatos/{id}`), e que ambos os perfis realizem upload de foto de perfil em formato JPEG, PNG ou WEBP (`PATCH /clientes/{id}/foto-perfil` e `PATCH /lavajatos/{id}/foto-perfil`).[^contrato-cliente-controller] [^contrato-lava-jato-controller] (localização: `ClienteController` seção Perfil; `LavaJatoController` seção Cadastro e busca)

# Critérios de aceitação

* O upload de foto de perfil deve aceitar apenas imagens JPEG, PNG ou WEBP via `multipart/form-data` (`arquivo`), retornando `502 Bad Gateway` se o provedor de armazenamento falhar.[^contrato-cliente-controller] [^contrato-lava-jato-controller] (localização: `PATCH .../foto-perfil`)
* A atualização do cliente atualiza cidade, estado, CPF, nome, sobrenome e telefone, validando titularidade pelo token Bearer; embora `email` seja exigido e validado no corpo do `PUT /clientes/{id}`, o serviço atual não altera o e-mail.[^contrato-cliente-controller] (localização: introdução e seção Perfil)
* **Pendências em aberto:** O comportamento de exclusão em `DELETE /lavajatos/{id}` (soft vs. hard delete), a ausência de rota simétrica de exclusão para cliente e a não alteração de e-mail em `PUT /clientes/{id}` constam em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md) e [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).

# Rastreabilidade

* Regido por [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md) e [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* Complementa [RF-002](./rf-002-cadastro-informacoes-basicas-usuario.md), [RF-003](./rf-003-cadastro-dados-lava-jato.md) e [RF-005](./rf-005-cadastro-nome-cliente.md).
* Envolve as entidades [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).

[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
