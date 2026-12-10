---
type: Entidade
title: Usuário
description: Conta base do sistema Washii, especializada nos perfis Cliente ou Lava-jato.
tags: [entidade, usuario, conta]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

Entidade base que representa toda conta criada no sistema Washii, podendo ser classificada em dois perfis: [Cliente](./cliente.md) ou [Lava-jato](./lava-jato.md).[^minimundo] (localização: parágrafo 2)

No banco PostgreSQL (tabela `usuario`), o registro é identificado por UUID alinhado a `auth.uid()` do Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)), sem acesso para `anon` e com `SELECT`, `INSERT` e `UPDATE` restritos ao próprio titular (`id = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.A)

Nos diagramas MER, confirma-se a especialização total e disjunta `(t, d)` em [Cliente](./cliente.md) e [Lava-jato](./lava-jato.md), bem como a ausência da coluna `senha` na tabela `usuario` (em consonância com a delegação ao Supabase Auth em [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) Contudo, o modelo lógico tipa `id` como `INT` em vez de `UUID`, conflitando com `auth.uid()` ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).

Nos contratos REST, confirma-se que `id` é `UUID`, que o registro e a autenticação (`POST /auth/register/*` e `POST /auth/login`) são intermediados pelo backend com o provedor de autenticação (retornando `502 Bad Gateway` em falha do provedor), e que `ClienteResponse` expõe também `tipoUsuario`, `createdAt` e `updatedAt`.[^contrato-auth-controller] [^contrato-cliente-controller] (localização: `AuthController` Cadastro e Autenticação; `ClienteController` `GET /clientes/{id}`) Por outro lado, o cadastro inicial não recebe `fotoPerfil` nem `telefone`, e a API trata `telefone` como campo textual único em `Cliente` e `Lava-jato` ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-auth-controller] [^contrato-cliente-controller] [^contrato-lava-jato-controller]

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do usuário (`PK INT` no modelo lógico; `UUID`/`auth.uid()` na arquitetura de segurança; ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] [^seguranca] | Sim | explicita |
| e-mail | Endereço eletrônico único em todo o sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md); `email VARCHAR` no modelo lógico). | Sim | explicita |
| senha | Credencial de acesso da conta (ausente nos diagramas MER; ver [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md)). | Sim | explicita |
| foto de perfil | Imagem associada à conta do usuário (`foto_perfil VARCHAR` no modelo lógico; `fotoPerfil` atualizada via `PATCH .../foto-perfil` em JPEG, PNG ou WEBP; ausente no registro inicial, ver [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md) e [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-cliente-controller] [^contrato-lava-jato-controller] | Não (no registro) / Sim (a confirmar) | explicita |
| status ativo | Indicador booleano (`ativo BOOLEAN` no modelo lógico; `ativo` em `ClienteResponse`) de ativação da conta ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)). | Sim | explicita |
| telefones | Um ou mais números de telefone de contato no minimundo/MER ([Telefone](./telefone.md)); nos contratos REST, campo textual único `telefone` em `PUT`/respostas de perfil, ausente no registro ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)). | Não (no registro) | explicita |
| cidade | Cidade do endereço básico do usuário (`cidade VARCHAR` no modelo lógico, agrupada em `endereco` no conceitual). | Sim | explicita |
| estado | Unidade federativa (estado) do endereço básico do usuário (`estado VARCHAR` no modelo lógico; padrão de duas letras na API).[^contrato-auth-controller] | Sim | explicita |
| perfil | Classificação do tipo de conta (`Cliente` ou `Lava-jato`, `tipoUsuario` em `ClienteResponse`), representada pela especialização `(t, d)` nos diagramas MER.[^contrato-cliente-controller] | Sim | explicita |
| createdAt / updatedAt | Timestamps de criação e última atualização retornados em `ClienteResponse`.[^contrato-cliente-controller] (localização: `GET /clientes/{id}`) | Sim (sistema) | explicita |

# Relacionamentos

* Um(a) Usuário se especializa em [Cliente](./cliente.md) ou [Lava-jato](./lava-jato.md) (cardinalidade: 1 para 0..1 em cada subtipo, disjunção total `(t, d)`).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 2; Modelo Conceitual BRMW)
* Um(a) Usuário possui [Telefone](./telefone.md) por meio da tabela associativa `usuario_telefone` (`id_usuario`, `id_telefone` e `id`) (cardinalidade: `1..1` para `1..N` no modelo conceitual; `1..1`–`0..N` via `usuario_telefone` no modelo lógico).[^minimundo] [^seguranca] [^diagrama-mer] (localização: minimundo parágrafo 2; segurança Seção 2 e Seção 3.E; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
