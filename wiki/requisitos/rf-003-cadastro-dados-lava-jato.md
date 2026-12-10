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
---

# Descrição

O sistema deve permitir e exigir que os estabelecimentos do perfil [Lava-jato](../atores/lava-jato.md) cadastrem dados específicos: CNPJ, razão social, nome fantasia, [capacidade de atendimento simultâneo](../glossario/capacidade-de-atendimento-simultaneo.md), endereço completo (logradouro, número, bairro, CEP) e coordenadas geográficas (latitude e longitude).[^requisitos] [^minimundo] (localização: tabela RF, linha RF03; minimundo parágrafo 3)

# Critérios de aceitação

* O CNPJ deve ser validado matematicamente e não pode se repetir em duas contas diferentes ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)).

# Rastreabilidade

* Regido por [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md).
* Envolve a entidade [Lava-jato](../entidades/lava-jato.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
