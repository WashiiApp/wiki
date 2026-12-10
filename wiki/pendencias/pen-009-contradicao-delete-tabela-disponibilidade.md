---
type: Pendência
codigo: PEN-009
title: Contradição sobre permissão de DELETE na tabela disponibilidade
description: O documento de segurança omite DELETE no GRANT de disponibilidade, mas declara uma política RLS de INSERT/UPDATE/DELETE para a mesma tabela.
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

A tabela `disponibilidade` (correspondente a [Dia de Expediente](../entidades/dia-de-expediente.md)) deve conceder permissão de exclusão física (`DELETE`) para o papel `authenticated` (permitindo ao [Lava-jato](../atores/lava-jato.md) remover dias de expediente via [Hard delete](../glossario/hard-delete.md)), ou deve manter apenas `SELECT`, `INSERT` e `UPDATE` sem `DELETE`?

# Onde surgiu

* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2, subseção `AUTHENTICATED` item 2 e tabela `RESUMO`) — concede apenas `SELECT`, `INSERT` e `UPDATE` para `authenticated` na tabela `disponibilidade` (sem `DELETE`).
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 3.B, item `disponibilidade`) — declara política RLS para `INSERT / UPDATE / DELETE` ("Gerenciamento exclusivo do lava-jato dono da agenda").
* **Evidência nos contratos REST ([LavaJatoController](../fontes/contrato-lava-jato-controller.md)):** O contrato expõe `DELETE /lavajatos/{id}/expedientes/{expedienteId}` (`204 No Content`), confirmando a necessidade operacional da exclusão de expedientes (em linha com a política RLS e reforçando a correção do `GRANT DELETE` ou sua substituição por inativação lógica).

# Opções

1. Adicionar `DELETE` ao `GRANT` de `disponibilidade` para `authenticated` (movendo-a para o grupo de tabelas com [Hard delete](../glossario/hard-delete.md) e avaliando impacto em [RNF-005](../requisitos/rnf-005-soft-delete.md) / [PEN-010](./pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).
2. Remover `DELETE` da política RLS de `disponibilidade`, mantendo apenas `SELECT`, `INSERT` e `UPDATE` (exigindo coluna de inativação/[soft delete](../glossario/soft-delete.md) caso um lava-jato deixe de atender em determinado dia).

# Impacto

Na arquitetura em duas camadas do PostgreSQL, sem `GRANT DELETE` na camada de objeto ([RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), qualquer comando `DELETE` em `disponibilidade` é bloqueado antes de a política RLS ([RNF-002](../requisitos/rnf-002-seguranca-rls.md)) ser avaliada, tornando a política inconsistente com o gerenciamento de expediente ([RF-004](../requisitos/rf-004-cadastro-dias-expediente.md)).
