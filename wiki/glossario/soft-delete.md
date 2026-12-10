---
type: Termo
title: Soft delete
description: Estratégia de exclusão lógica em banco de dados que preserva os registros originais e seus históricos.
tags: [glossario, banco-de-dados, soft-delete]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Técnica de persistência exigida por [RNF-005](../requisitos/rnf-005-soft-delete.md) na qual registros logicamente removidos são preservados no banco de dados para manter integridade histórica.[^requisitos] (localização: tabela RNF, linha RNF05)

A relação entre soft delete e o campo `status ativo` (`true`/`false`) nas entidades está registrada em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md). A adoção de [Hard delete](./hard-delete.md) em cinco tabelas no documento de segurança, em contraste com a exigência geral de soft delete, está aberta em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).[^seguranca] (localização: Seção 2, subseção 3)

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
