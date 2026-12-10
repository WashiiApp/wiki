---
type: Fonte
title: Contrato de API - LavaJatoController
description: Especificação dos endpoints REST de busca por proximidade, dados cadastrais, expediente, serviços, avaliações, preços por categoria e horários disponíveis.
categoria: outro
arquivo_original: raw/contrato-lava-jato-controller.md
tags: [fonte, contrato-api, lava-jato, expediente, servico, avaliacao, disponibilidade]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-lava-jato-controller.md).

# Resumo

O documento especifica o contrato REST do `LAVA_JATO_CONTROLLER`, abrangendo operações públicas e de gestão do estabelecimento (com observação de que a configuração atual mantém as rotas públicas, comparando o usuário autenticado quando aplicável e retornando `400 Bad Request` na divergência, além de `401` para token Bearer inválido):

* **Cadastro e busca:** `GET /lavajatos/{id}`, `GET /lavajatos/proximos` (`latitude`, `longitude`, `raioKm` padrão 10 e máximo 100 km, `limite` 1–100, retornando `distanciaMetros`), `PUT /lavajatos/{id}`, `PATCH /lavajatos/{id}/foto-perfil` (JPEG, PNG ou WEBP) e `DELETE /lavajatos/{id}`.
* **Expediente:** `POST`, `GET`, `PUT` e `DELETE` em `/lavajatos/{id}/expedientes` (com `diaSemanaId`, `horarioInicio` e `horarioTermino > horarioInicio`).
* **Serviços e Preços:** `POST`, `GET` (lista e detalhe), `PUT`, `DELETE` e `PATCH .../status` em `/lavajatos/{lavaJatoId}/servicos` (destacando `500` na ausência de token em `PATCH .../status` e `409` por nome duplicado no mesmo estabelecimento), além de `GET`, `POST`, `PUT` e `DELETE` em `/lavajatos/{lavaJatoId}/servicos/{servicoId}/precos` (`categoriaVeiculoId`, `duracao`, `preco`).
* **Avaliações:** `GET`, `POST` e `DELETE` em `/lavajatos/{lavaJatoId}/servicos/{servicoId}/avaliacoes` (nota de 1 a 5, restrição de uso prévio do serviço e `409` por duplicidade; no `POST`, aceita `clienteId` sem token quando não há autenticação).
* **Horários disponíveis:** `GET /lavajatos/{id}/horarios-disponiveis` com `servicoIds`, `categoriaVeiculoId` e `data` opcional (padrão data atual), bloqueando datas passadas, serviços duplicados, inativos ou sem preço para a categoria.

# Páginas criadas ou enriquecidas

* **Entidades:** [Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Dia da Semana](../entidades/dia-da-semana.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Avaliação](../entidades/avaliacao.md), [Telefone](../entidades/telefone.md).
* **Requisitos:** [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md), [RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md), [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md), [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md).
* **Regras de Negócio:** [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md), [RN-011](../regras-de-negocio/rn-011-vedacao-agendamento-retroativo.md), [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md), [RN-014](../regras-de-negocio/rn-014-consistencia-servicos-expediente-limites-busca.md).
* **Pendências:** [PEN-004](../pendencias/pen-004-busca-proximidade-categorias-mapas.md), [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md), [PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md), [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md), [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md), [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md), [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
