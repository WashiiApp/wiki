---
type: Fonte
title: Contrato de API - CategoriaServicoController
description: Especificação do endpoint REST público para consulta das categorias de serviço disponíveis no Washii.
categoria: outro
arquivo_original: raw/contrato-categoria-servico-controller.md
tags: [fonte, contrato-api, categoria-servico, dominio]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-categoria-servico-controller.md).

# Resumo

O documento especifica o contrato REST do `CATEGORIA_SERVICO_CONTROLLER`, expondo apenas a consulta pública das categorias de serviço:

* **`GET /categorias-servicos`:** sem parâmetros ou corpo; retorna `200 OK` com lista de objetos `{ "id": "UUID", "nome": "" }` (ou `500 Internal Server Error` em erro interno inesperado).

# Páginas criadas ou enriquecidas

* **Entidades:** [Categoria de Serviço](../entidades/categoria-servico.md).
* **Requisitos:** [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md).
* **Regras de Negócio:** [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md).
* **Pendências:** [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
