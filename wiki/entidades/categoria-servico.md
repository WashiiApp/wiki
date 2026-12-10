---
type: Entidade
title: Categoria de Serviço
description: Tabela de domínio que agrupa os serviços oferecidos pelos lava-jatos por categoria funcional.
tags: [entidade, dominio, categoria, servico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
---

# Descrição

Entidade de domínio (tabela `categoria_servico`) que representa a classificação funcional de um [Serviço](./servico.md) oferecido por um [Lava-jato](./lava-jato.md) (ver termo [Categoria de serviço](../glossario/categoria-de-servico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Modelo Lógico BRMW)

No banco PostgreSQL, `categoria_servico` é uma tabela de domínio estática com leitura (`SELECT`) pública para os papéis `anon` e `authenticated` ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), sem permissão de escrita pelos usuários.[^seguranca] (localização: Seção 2, subseções ANON, AUTHENTICATED item 1 e tabela RESUMO) O contrato `CategoriaServicoController` confirma a exposição pública de leitura em `GET /categorias-servicos`, retornando objetos `{ "id": "UUID", "nome": "" }` (confirmando `UUID` frente a [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^contrato-categoria-servico-controller] (localização: seção Consulta) A lista completa de valores permitidos permanece em aberto em [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da categoria de serviço (`PK INT` no modelo lógico; `UUID` no contrato `GET /categorias-servicos`).[^diagrama-mer] [^contrato-categoria-servico-controller] (localização: Modelo Conceitual e Lógico; `CategoriaServicoController`) | Sim | explicita |
| nome | Nome da categoria de serviço (`VARCHAR` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |

# Relacionamentos

* Um(a) Categoria de Serviço classifica [Serviço](./servico.md) (cardinalidade: `1` para `0..N` nos modelos conceitual e lógico).[^diagrama-mer] (localização: relacionamento `tem` no Modelo Conceitual; ligação `categoria_servico`–`servico` no Modelo Lógico)

[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-categoria-servico-controller]: [Contrato de API - CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)
