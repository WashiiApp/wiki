---
type: Pendência
codigo: PEN-016
title: Terminologia de status em UC17, notificação/média de avaliação e persistência de filtros favoritos em UC19
description: UC17 usa status "realizado" e "pendentes" fora da enumeração oficial e traz pós-condições vagas sobre notificação e média; UC19 introduz filtros favoritos e exportação sem respaldo em requisitos.md ou seguranca.md.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc17, resource: /fontes/uc17-avaliar-servico-realizado.md, title: Caso de Uso UC17 - Avaliar Serviço Realizado }
  - { id: uc19, resource: /fontes/uc19-gerar-relatorios-operacionais.md, title: Caso de Uso UC19 - Gerar Relatórios Operacionais }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Pergunta

1. Em [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md), os termos `"realizado"` e `"pendentes"` são apenas sinônimos informais de `concluído` e `agendado` (devendo ser padronizados conforme [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md), [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md), [UC-013](../casos-de-uso/uc-013-gerenciar-status-agendamento.md) e [UC-015](../casos-de-uso/uc-015-consultar-agendamentos-do-dia.md)), ou representam estados distintos (relacionado a [PEN-001](./pen-001-status-em-andamento-agendamento.md))?
2. Ao registrar uma [Avaliação](../entidades/avaliacao.md), o sistema deve disparar automaticamente uma [Notificação](../entidades/notificacao.md) ao [Lava-jato](../atores/lava-jato.md) (esclarecendo a frase vaga "pode ser notificado, caso exista mecanismo de notificação configurado"), e a média de notas deve ser calculada por estabelecimento, por serviço ou ambos?
3. Os **filtros favoritos salvos** (`FA02`) e a **exportação em PDF/CSV** (`FA01`) especificados em [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md) farão parte oficial do escopo do Washii? Em caso positivo, deve-se adicionar RF correspondente e modelar a nova tabela (e suas políticas `GRANT`/RLS) para persistir filtros favoritos?

# Onde surgiu

* [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) (Seção 1, Seção 3, Seção 4 pós-condições 4 e 5, Seção 5, EX01 e EX06) — emprega `"realizado"` e `"pendentes"`, e afirma que o lava-jato "pode ser notificado, caso exista mecanismo configurado" e que a nota compõe a média "do estabelecimento e/ou serviço".
* [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md) (`FA01` e `FA02`) — introduz exportação PDF/CSV e persistência de combinações de filtros favoritas, não mencionadas em [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) nem em `seguranca.md`.

# Opções

1. Padronizar `"realizado"` -> `concluído` e `"pendentes"` -> `agendado` em `UC17`; definir claramente se nova avaliação gera notificação e se a média é exibida tanto por serviço quanto agregada por lava-jato; e formalizar (ou descartar) exportação PDF/CSV e persistência de filtros favoritos no modelo de dados e na segurança.
2. Manter `FA02` de `UC19` apenas em armazenamento local do navegador (sem nova tabela no PostgreSQL) e dispensar notificação automática para avaliações.

# Impacto

Afeta a consistência da enumeração de status de [Agendamento](../entidades/agendamento.md), o escopo de notificações ([PEN-006](./pen-006-notificacoes-automaticas-manuais-autenticacao.md)), o cálculo de reputação em [Avaliação](../entidades/avaliacao.md) e o modelo de dados/segurança para relatórios ([PEN-003](./pen-003-escopo-painel-gerencial-relatorios.md)).
