---
type: Caso de Uso
codigo: UC-000
title: <verbo + objeto>
description: <uma frase>
tags: []
origem: explicita
status: draft
generated: { by: <agente>/<modelo>, at: <AAAA-MM-DDTHH:MM:SS-03:00> }
sources:
  - { id: <id-da-fonte>, resource: /fontes/<slug>.md, title: <título> }
---

# Ator
* Principal: [Ator](../atores/slug.md)
* Secundários: …

# Objetivo
… .[^<id-da-fonte>] (localização: seção X)

# Pré-condições
* …

# Fluxo principal
1. O ator …
2. O sistema …
3. …

# Fluxos alternativos
* **2a.** Se …, então … (retorna ao passo …).

# Fluxos de exceção
* **3a.** Se …, o sistema … .

# Pós-condições
* …

# Rastreabilidade
* Realiza [RF-000](../requisitos/rf-000-slug.md).
* Aplica [RN-000](../regras-de-negocio/rn-000-slug.md).
* Manipula a entidade [Entidade](../entidades/slug.md).

[^<id-da-fonte>]: <título da fonte>
