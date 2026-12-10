---
type: Regra de Negócio
codigo: RN-009
title: Isolamento de Dados Privados por Titularidade
description: Restringe leitura privada e qualquer modificação de perfis, contatos, veículos, catálogo, agenda e avaliações exclusivamente ao usuário proprietário do registro.
tags: [regra-de-negocio, seguranca, rls, isolamento, titularidade]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Regra

Quando um usuário autenticado (`authenticated`) tentar visualizar registros privados ou criar, alterar ou excluir registros de perfil, contato, recursos próprios ou avaliações, então o sistema deve garantir [isolamento multi-tenant](../glossario/isolamento-multi-tenant.md) por titularidade (`auth.uid()`):[^seguranca] (localização: Seção 1 e Seção 3, módulos A, B, C, E e F)

* Em [Usuário](../entidades/usuario.md) (`usuario`) e [Cliente](../entidades/cliente.md) (`cliente`), leitura (`SELECT`), criação (`INSERT`) e atualização (`UPDATE`) são restritas exclusivamente ao próprio titular (`id = auth.uid()`).[^seguranca] (localização: Seção 3.A)
* Em [Lava-jato](../entidades/lava-jato.md) (`lava_jato`), criação e atualização (`INSERT`, `UPDATE`) são restritas exclusivamente ao dono do estabelecimento (`id = auth.uid()`).[^seguranca] (localização: Seção 3.A)
* Em [Serviço](../entidades/servico.md) (`servico`), [Dia de Expediente](../entidades/dia-de-expediente.md) (`disponibilidade`) e [Customização de Serviço](../entidades/customizacao-servico.md) (`categoria_veiculo_servico`), operações de escrita são restritas exclusivamente ao lava-jato proprietário.[^seguranca] (localização: Seção 3.B)
* Em [Veículo](../entidades/veiculo.md) (`veiculo`), leitura, criação e atualização (`SELECT`, `INSERT`, `UPDATE`) são restritas exclusivamente ao cliente titular (`id_cliente = auth.uid()`).[^seguranca] (localização: Seção 3.C)
* Em [Telefone](../entidades/telefone.md) (`telefone` e `usuario_telefone`), leitura e manipulação (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) são restritas exclusivamente ao usuário titular (`id_usuario = auth.uid()`).[^seguranca] (localização: Seção 3.E)
* Em [Avaliação](../entidades/avaliacao.md) (`avaliacao`), criação, edição e exclusão (`INSERT`, `UPDATE`, `DELETE`) são restritas exclusivamente ao cliente que realizou o atendimento e criou o registro.[^seguranca] (localização: Seção 3.F)

# Exceções

* A leitura (`SELECT`) de `lava_jato`, `servico` (ativos), `disponibilidade`, `categoria_veiculo_servico` e `avaliacao` é pública conforme [RN-008](./rn-008-acesso-publico-vitrine-catalogo.md).
* **Contradições em aberto:** Divergência sobre permissão de `DELETE` em `disponibilidade` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)) e uso de [Hard delete](../glossario/hard-delete.md) em `telefone`, `usuario_telefone`, `categoria_veiculo_servico` e `avaliacao` face a [RNF-005](../requisitos/rnf-005-soft-delete.md) ([PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)).
* **Contradições na API REST:** Embora `ClienteController` exija token Bearer e valide titularidade em todas as rotas (retornando `400 Bad Request` na divergência), `LavaJatoController` mantém rotas públicas na configuração atual (chegando a aceitar `POST .../avaliacoes` sem token e a retornar `500` em `PATCH .../status` sem token — ver [PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)).[^contrato-cliente-controller] [^contrato-lava-jato-controller]

# Entidades afetadas

* [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md) — isolamento de perfil por `id = auth.uid()`.
* [Telefone](../entidades/telefone.md) — isolamento de contatos por `id_usuario = auth.uid()`.
* [Veículo](../entidades/veiculo.md) — isolamento de veículos do cliente por `id_cliente = auth.uid()`.
* [Serviço](../entidades/servico.md), [Dia de Expediente](../entidades/dia-de-expediente.md) e [Customização de Serviço](../entidades/customizacao-servico.md) — escrita restrita ao lava-jato proprietário.
* [Avaliação](../entidades/avaliacao.md) — escrita e exclusão restritas ao cliente autor do registro.

# Rastreabilidade

* Rege [RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md), [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md), [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md), [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md), [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md) e [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md).

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
