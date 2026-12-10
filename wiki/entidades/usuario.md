---
type: Entidade
title: Usuário
description: Conta base do sistema Washii, especializada nos perfis Cliente ou Lava-jato.
tags: [entidade, usuario, conta]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

Entidade base que representa toda conta criada no sistema Washii, podendo ser classificada em dois perfis: [Cliente](./cliente.md) ou [Lava-jato](./lava-jato.md).[^minimundo] (localização: parágrafo 2)

No banco PostgreSQL (tabela `usuario`), o registro é identificado por UUID alinhado a `auth.uid()` do Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)), sem acesso para `anon` e com `SELECT`, `INSERT` e `UPDATE` restritos ao próprio titular (`id = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.A) A permanência do atributo `senha` na tabela `usuario` frente ao Supabase Auth está aberta em [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| e-mail | Endereço eletrônico único em todo o sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)). | Sim | explicita |
| senha | Credencial de acesso da conta. | Sim | explicita |
| foto de perfil | Imagem associada à conta do usuário ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)). | Sim (a confirmar) | explicita |
| status ativo | Indicador booleano (`true` ou `false`) de ativação da conta ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)). | Sim | explicita |
| telefones | Um ou mais números de telefone de contato (normalizados nas tabelas `telefone` e `usuario_telefone`, ver [Telefone](./telefone.md)). | Sim (ao menos 1) | explicita |
| cidade | Cidade do endereço básico do usuário. | Sim | explicita |
| estado | Unidade federativa (estado) do endereço básico do usuário. | Sim | explicita |
| perfil | Classificação do tipo de conta (`Cliente` ou `Lava-jato`). | Sim | explicita |

# Relacionamentos

* Um(a) Usuário se especializa em [Cliente](./cliente.md) ou [Lava-jato](./lava-jato.md) (cardinalidade: 1 para 0..1 em cada subtipo, disjunção total).[^minimundo] (localização: parágrafo 2)
* Um(a) Usuário possui [Telefone](./telefone.md) por meio da tabela associativa `usuario_telefone` (`id_usuario = auth.uid()`) (cardinalidade: 1 para 1..N no domínio).[^minimundo] [^seguranca] (localização: minimundo parágrafo 2; segurança Seção 2 e Seção 3.E)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
