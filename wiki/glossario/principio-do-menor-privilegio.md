---
type: Termo
title: Princípio do Menor Privilégio
description: Diretriz de segurança que concede a cada papel de banco de dados apenas as permissões mínimas necessárias para suas operações.
tags: [glossario, seguranca, grant, revoke, postgresql]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Definição

Princípio de controle de acesso aplicado na camada de objetos do banco PostgreSQL do Washii por meio dos comandos `GRANT` e `REVOKE` ([RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)), restringindo cada papel (`anon` e `authenticated`) exclusivamente às tabelas e operações estritamente necessárias antes mesmo de qualquer consulta ser executada.[^seguranca] (localização: introdução e Seções 1 e 2)

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
