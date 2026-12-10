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
---

# Descrição

Entidade que representa cada telefone de contato cadastrado para um [Usuário](./usuario.md). Enquanto o minimundo e [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) descrevem "um ou mais telefones" como informação básica do usuário,[^minimundo] [^requisitos] (localização: minimundo parágrafo 2; tabela RF, linha RF02) o documento de segurança explicita a normalização no banco PostgreSQL nas tabelas `telefone` e `usuario_telefone` (Módulo de Contato).[^seguranca] (localização: Seção 2, subseção 3 e tabela RESUMO; Seção 3.E)

Sob o controle de acesso ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RNF-002](../requisitos/rnf-002-seguranca-rls.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), `telefone` e `usuario_telefone` não possuem acesso para `anon` e permitem `SELECT`, `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)) apenas ao usuário proprietário (`id_usuario = auth.uid()`).[^seguranca] (localização: Seção 2, subseção 3; Seção 3.E) A adoção de exclusão física em contraste com [RNF-005](../requisitos/rnf-005-soft-delete.md) está registrada em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| número | Número de telefone de contato do usuário (especificado no minimundo e em RF-002 como "um ou mais telefones"; formato e colunas físicas detalhadas não foram especificados nas fontes). | Sim | explicita |

# Relacionamentos

* Um(a) Telefone vincula-se a [Usuário](./usuario.md) por meio da tabela associativa `usuario_telefone` contendo `id_usuario` (cardinalidade conceitual: 1..N telefones por Usuário segundo o minimundo; a tabela associativa sugere suporte relacional N..M no banco físico).[^minimundo] [^seguranca] (localização: minimundo parágrafo 2; segurança Seção 2 e Seção 3.E)

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
