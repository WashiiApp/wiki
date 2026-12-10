---
type: Entidade
title: Telefone
description: Registro normalizado de número de telefone de contato vinculado a um Usuário por meio da tabela associativa usuario_telefone.
tags: [entidade, telefone, contato, usuario]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
---

# Descrição

Entidade que representa cada telefone de contato cadastrado para um [Usuário](./usuario.md). Enquanto o minimundo e [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) descrevem "um ou mais telefones" como informação básica do usuário,[^minimundo] [^requisitos] (localização: minimundo parágrafo 2; tabela RF, linha RF02) o documento de segurança e os diagramas MER explicitam a normalização nas tabelas `telefone` e `usuario_telefone` (com `DDD`/`ddd` e `numero`).[^seguranca] [^diagrama-mer] (localização: segurança Seção 2 e Seção 3.E; Modelo Conceitual e Modelo Lógico BRMW)

Sob o controle de acesso ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RNF-002](../requisitos/rnf-002-seguranca-rls.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), `telefone` e `usuario_telefone` não possuem acesso para `anon` e permitem `SELECT`, `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)) apenas ao usuário proprietário (`id_usuario = auth.uid()`).[^seguranca] (localização: Seção 2, subseção 3; Seção 3.E) A adoção de exclusão física em contraste com [RNF-005](../requisitos/rnf-005-soft-delete.md) está registrada em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), e a marcação tripla de `PK` (`id`, `id_usuario`, `id_telefone`) em `usuario_telefone` no modelo lógico consta em [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).

**Contradição nos contratos REST:** Nos contratos de `AuthController`, `ClienteController` e `LavaJatoController`, não existem endpoints para gerenciar múltiplos telefones nem separação entre `ddd` e `numero`: o cadastro inicial (`POST /auth/register/*`) não recebe telefone, e `GET /clientes/{id}`, `PUT /clientes/{id}` e `PUT /lavajatos/{id}` expõem apenas um campo textual único `telefone` ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-auth-controller] [^contrato-cliente-controller] [^contrato-lava-jato-controller] (localização: `AuthController`; `ClienteController` seção Perfil; `LavaJatoController` `PUT /lavajatos/{id}`)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único do telefone (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| DDD | Código de discagem direta à distância (`DDD` no conceitual; `ddd VARCHAR` no lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| número | Número do telefone de contato (`numero VARCHAR` no modelo lógico).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 2; Modelo Conceitual e Modelo Lógico) | Sim | explicita |

# Relacionamentos

* Um(a) Telefone vincula-se a [Usuário](./usuario.md) por meio da tabela associativa `usuario_telefone` contendo `id`, `id_usuario` e `id_telefone` (cardinalidade: `1..N` por usuário no modelo conceitual; `0..N` via `usuario_telefone` no modelo lógico).[^minimundo] [^seguranca] [^diagrama-mer] (localização: minimundo parágrafo 2; segurança Seção 2 e Seção 3.E; Modelo Conceitual e Lógico BRMW)

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
