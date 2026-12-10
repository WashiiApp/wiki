---
type: Fonte
title: Caso de Uso UC06 - Gerenciar Serviços
description: Especificação do caso de uso UC06 detalhando cadastro, edição, configuração de preço/duração por categoria de veículo e ativação/desativação de serviços pelo Lava-jato.
categoria: outro
arquivo_original: raw/UC06-gerenciar-servicos.md
tags: [fonte, caso-de-uso, uc06, servico]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/UC06-gerenciar-servicos.md).

# Resumo

Especificação do caso de uso [UC-006 Gerenciar Serviços](../casos-de-uso/uc-006-gerenciar-servicos.md) (`UC06`), contemplando cadastro de serviço com customização obrigatória de ao menos uma categoria de veículo, edição com congelamento de preço em agendamentos já realizados ([RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md)), inclusão/remoção de categorias atendidas, ativação/desativação preservando visibilidade ao dono e ao histórico, unicidade de nome por lava-jato e bloqueio de exclusão física quando há agendamentos vinculados.

# Páginas relacionadas

* Caso de uso: [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md).
* Regra de negócio extraída: [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md).
* Pendências relacionadas: [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md), [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md) e [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md).
