---
type: Entidade
title: Categoria de Veículo
description: Tabela de domínio que classifica os tipos de veículo para cadastro e precificação customizada de serviços.
tags: [entidade, dominio, categoria, veiculo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Descrição

Entidade de domínio (tabela `categoria_veiculo`) que representa as classificações de porte ou tipo de automóvel/motocicleta suportadas pelo sistema Washii (ver termo [Categoria de veículo](../glossario/categoria-de-veiculo.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 4; Modelo Conceitual e Modelo Lógico BRMW)

No banco PostgreSQL, `categoria_veiculo` é uma tabela de domínio estática com leitura (`SELECT`) pública para os papéis `anon` e `authenticated` ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), sem permissão de escrita pelos usuários.[^seguranca] (localização: Seção 2, subseções ANON, AUTHENTICATED item 1 e tabela RESUMO) O contrato `CategoriaVeiculoController` confirma a exposição pública de leitura em `GET /categorias-veiculos`, retornando objetos `{ "id": "UUID", "nome": "" }` (confirmando `UUID` frente a [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^contrato-categoria-veiculo-controller] (localização: seção Consulta)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da categoria de veículo (`PK INT` no modelo lógico; `UUID` no contrato `GET /categorias-veiculos`).[^diagrama-mer] [^contrato-categoria-veiculo-controller] (localização: Modelo Conceitual e Lógico; `CategoriaVeiculoController`) | Sim | explicita |
| nome | Nome da categoria (ex.: `moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`; `VARCHAR` no modelo lógico).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 4; Modelo Conceitual e Modelo Lógico) | Sim | explicita |

# Relacionamentos

* Um(a) Categoria de Veículo classifica [Veículo](./veiculo.md) (cardinalidade: `1` para `0..N` nos modelos conceitual e lógico).[^diagrama-mer] (localização: relacionamento `tem` no Modelo Conceitual; ligação `categoria_veiculo`–`veiculo` no Modelo Lógico)
* Um(a) Categoria de Veículo associa-se a [Serviço](./servico.md) por meio da entidade associativa [Customização de Serviço](./customizacao-servico.md) (`categoria_veiculo_servico`) (cardinalidade: `1..N` no conceitual; `1` para `0..N` no lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^contrato-categoria-veiculo-controller]: [Contrato de API - CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md)
