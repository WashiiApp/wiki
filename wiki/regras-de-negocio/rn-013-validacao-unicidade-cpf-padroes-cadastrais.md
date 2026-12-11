---
type: Regra de Negócio
codigo: RN-013
title: Validação e Unicidade de CPF e Padrões Cadastrais
description: Exige CPF de 11 dígitos único para clientes, senha entre 8 e 72 caracteres, UF de duas letras e formatos válidos de CEP, coordenadas e imagem de perfil.
tags: [regra-de-negocio, cadastro, validacao, cpf, senha]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Regra

Quando um [Usuário](../entidades/usuario.md) se cadastra, autentica ou atualiza seu perfil, então o sistema deve validar os seguintes padrões e unicidades:[^contrato-auth-controller] [^contrato-cliente-controller] [^contrato-lava-jato-controller]

1. **CPF único do Cliente:** O `cpf` do [Cliente](../entidades/cliente.md) deve conter exatamente 11 dígitos numéricos e ser único no sistema, retornando `409 Conflict` em caso de duplicidade.[^contrato-auth-controller] [^contrato-cliente-controller] (localização: `AuthController` `POST /auth/register/cliente`; `ClienteController` `PUT /clientes/{id}`)
2. **Senha:** No cadastro, a senha deve possuir entre 8 e 72 caracteres; no login, no máximo 72 caracteres.[^contrato-auth-controller] (localização: seção Cadastro e Autenticação)
3. **Endereço e Coordenadas:** O `estado` (UF) no cadastro de cliente deve seguir o padrão de duas letras; no cadastro de [Lava-jato](../entidades/lava-jato.md), `cep` e `cnpj` devem respeitar seus formatos válidos e `coordenadas` (`latitude` entre -90 e 90 e `longitude` entre -180 e 180) devem estar dentro dos limites geográficos.[^contrato-auth-controller] [^contrato-lava-jato-controller] (localização: `AuthController` `POST /auth/register/*`; `LavaJatoController` `GET /lavajatos/proximos`)
4. **Foto de perfil:** O arquivo enviado para foto de perfil deve ser não nulo/não vazio, possuir formato MIME válido (`image/jpeg`, `image/png` ou `image/webp`) e respeitar o limite máximo de **5 MB** ([RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md)).[^contrato-cliente-controller] [^contrato-lava-jato-controller] [^object-store] (localização: `PATCH .../foto-perfil`; `object_store` Configuração de Multipart e Serviços)

# Exceções

* No `PUT /clientes/{id}`, o campo `email` é exigido e validado no request, mas o serviço atual não altera o e-mail cadastrado ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-cliente-controller] (localização: introdução)

# Entidades afetadas

* [Usuário](../entidades/usuario.md) — validações de e-mail, senha, estado e foto de perfil.
* [Cliente](../entidades/cliente.md) — validação de formato e unicidade do `cpf`.
* [Lava-jato](../entidades/lava-jato.md) — validação de `cep`, `cnpj`, coordenadas geográficas e foto de perfil.

# Rastreabilidade

* Rege [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md), [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md), [RF-026](../requisitos/rf-026-autenticacao-gestao-sessao.md), [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md) e [RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md).
* Complementa [RN-006](./rn-006-unicidade-validacao-estabelecimento.md).

[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
