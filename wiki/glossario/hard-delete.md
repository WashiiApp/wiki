---
type: Termo
title: Hard delete
description: Exclusão física permanente de registros no banco de dados por meio do comando SQL DELETE.
tags: [glossario, banco-de-dados, hard-delete, seguranca]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Operação de exclusão física de registros no banco de dados (`DELETE`), habilitada explicitamente na camada de privilégios `GRANT` para usuários autenticados em cinco tabelas do Washii: itens associativos (`agendamento_servico`, `categoria_veiculo_servico`), contatos e associações (`telefone`, `usuario_telefone`) e feedback próprio (`avaliacao`).[^seguranca] (localização: Seção 2, subseção 3 e tabela RESUMO)

O uso de hard delete contrapõe-se à exigência geral de [Soft delete](./soft-delete.md) prevista em [RNF-005](../requisitos/rnf-005-soft-delete.md); essa contradição está registrada em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
