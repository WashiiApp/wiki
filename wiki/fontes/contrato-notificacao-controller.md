---
type: Fonte
title: Contrato de API - NotificacaoController
description: Especificação dos endpoints REST para consulta paginada ou filtrada de notificações de clientes e lava-jatos e marcação de leitura.
categoria: outro
arquivo_original: raw/contrato-notificacao-controller.md
tags: [fonte, contrato-api, notificacao, leitura]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/contrato-notificacao-controller.md).

# Resumo

O documento especifica o contrato REST do `NOTIFICACAO_CONTROLLER`, responsável por listar notificações destinadas a clientes ou lava-jatos e marcá-las como lidas:

* **Segurança atual:** as rotas estão configuradas como públicas; quando um token Bearer válido é enviado, o serviço valida a titularidade e retorna `400 Bad Request` caso o identificador pertença a outro usuário (ou `401 Unauthorized` se o token for inválido).
* **Consultas (`GET /notificacoes/cliente/{clienteId}` e `GET /notificacoes/lava-jato/{lavaJatoId}`):** aceitam filtro opcional `lida` (`boolean`) e paginação opcional (`page`, `size`; se omitidos, retornam lista completa; se ao menos um for informado, retornam página Spring com tamanho padrão 20 e máximo 100). Cada item `NotificacaoResponse` contém `id`, `agendamentoId`, `titulo`, `mensagem`, `data`, `hora`, `lida`, `tipoRemetente` e `createdAt`.
* **Leitura (`PATCH /notificacoes/{id}/ler`):** marca a notificação como lida (`lida: true`) e retorna o `NotificacaoResponse` atualizado (`200 OK`) ou `404 Not Found`.

# Páginas criadas ou enriquecidas

* **Entidades:** [Notificação](../entidades/notificacao.md).
* **Requisitos:** [RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md), [RF-027](../requisitos/rf-027-consultar-marcar-leitura-notificacoes.md).
* **Regras de Negócio:** [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md).
* **Pendências:** [PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md), [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md).
* **Sínteses:** [Contratos de API REST](../sinteses/contratos-api.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
