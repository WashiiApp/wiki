---
type: Fonte
title: Contrato de API - CategoriaVeiculoController
description: Especificação do endpoint REST público para consulta das categorias de veículo disponíveis no Washii.
categoria: outro
arquivo_original: raw/contrato-categoria-veiculo-controller.md
tags: [fonte, contrato-api, categoria-veiculo, dominio]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-categoria-veiculo-controller.md).

# Resumo

O documento especifica o contrato REST do `CATEGORIA_VEICULO_CONTROLLER`, expondo apenas a consulta pública das categorias de veículo:

* **`GET /categorias-veiculos`:** sem parâmetros ou corpo; retorna `200 OK` com lista de objetos `{ "id": "UUID", "nome": "" }` (ou `500 Internal Server Error` em erro interno inesperado).

# Páginas criadas ou enriquecidas

* **Entidades:** [Categoria de Veículo](../entidades/categoria-veiculo.md).
* **Requisitos:** [RF-007](../requisitos/rf-007-dados-veiculo.md), [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).
* **Regras de Negócio:** [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md).
* **Pendências:** [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
