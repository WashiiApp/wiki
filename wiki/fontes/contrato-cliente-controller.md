---
type: Fonte
title: Contrato de API - ClienteController
description: Especificação dos endpoints REST para consulta e atualização de perfil, foto de perfil e gerenciamento de veículos do cliente.
categoria: outro
arquivo_original: raw/contrato-cliente-controller.md
tags: [fonte, contrato-api, cliente, veiculo, perfil]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-cliente-controller.md).

# Resumo

O documento especifica o contrato REST do `CLIENTE_CONTROLLER`, cujas rotas exigem `Authorization: Bearer <token>` e verificam a titularidade do cliente autenticado (retornando `400 Bad Request` em caso de divergência e utilizando `StandardError` nos erros):

* **Perfil do Cliente:** `GET /clientes/{id}` (retorna `ClienteResponse` com `id`, `email`, `fotoPerfil`, `ativo`, `tipoUsuario`, `cidade`, `estado`, `cpf`, `sobreNome`, `primeiroNome`, `telefone`, `createdAt` e `updatedAt`); `PUT /clientes/{id}` (atualiza cidade, estado, CPF, nome, sobrenome e telefone, validando `email` no payload sem alterá-lo); e `PATCH /clientes/{id}/foto-perfil` (`multipart/form-data` com JPEG, PNG ou WEBP e possível `502` no provedor de armazenamento).
* **Veículos do Cliente:** `POST /clientes/{clienteId}/veiculos` (`201 Created`), `GET /clientes/{clienteId}/veiculos` (lista de `VeiculoDTO`), `GET /clientes/veiculos/placa/{placa}`, `PUT /clientes/{clienteId}/veiculos/{veiculoId}` (`204 No Content`) e `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` (`204 No Content`, marcando o veículo como inativo).

# Páginas criadas ou enriquecidas

* **Entidades:** [Cliente](../entidades/cliente.md), [Usuário](../entidades/usuario.md), [Telefone](../entidades/telefone.md), [Veículo](../entidades/veiculo.md).
* **Requisitos:** [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md), [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md), [RF-007](../requisitos/rf-007-dados-veiculo.md), [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md), [RNF-005](../requisitos/rnf-005-soft-delete.md).
* **Regras de Negócio:** [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* **Pendências:** [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md), [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md), [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
