---
type: Ator
title: Visitante
description: Usuário não autenticado (papel anon) com acesso exclusivo de leitura à vitrine e ao catálogo público da plataforma Washii.
tags: [ator, visitante, anon, seguranca]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Papel no sistema

O **Visitante** representa o usuário não autenticado na plataforma Washii, associado ao papel de banco de dados `anon`.[^seguranca] (localização: Seção 2, subseção ANON; Seção 3.A, item `lava_jato`)

Conforme [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md), o Visitante possui permissão exclusiva de leitura (`SELECT`) nas tabelas de vitrine, catálogo público e tabelas de domínio/apoio:[^seguranca] (localização: Seção 2, subseção ANON e tabela RESUMO)

* Buscar estabelecimentos de [Lava-jato](../entidades/lava-jato.md) (`lava_jato`).[^seguranca] (localização: Seção 2, subseção ANON; Seção 3.A)
* Consultar [Serviços](../entidades/servico.md) ativos (`servico`, onde `ativo = true`), seus preços e durações em [Customização de Serviço](../entidades/customizacao-servico.md) (`categoria_veiculo_servico`) e os [Dias de Expediente](../entidades/dia-de-expediente.md) (`disponibilidade`).[^seguranca] (localização: Seção 2, subseção ANON; Seção 3.B)
* Visualizar [Avaliações](../entidades/avaliacao.md) públicas dos estabelecimentos (`avaliacao`).[^seguranca] (localização: Seção 2, subseção ANON; Seção 3.F)
* Ler tabelas de domínio estáticas: `categoria_servico` ([Categoria de serviço](../glossario/categoria-de-servico.md)), `categoria_veiculo` ([Categoria de veículo](../glossario/categoria-de-veiculo.md)) e `dias_semana`.[^seguranca] (localização: Seção 2, subseção ANON e tabela RESUMO)

O Visitante não possui qualquer permissão (`SELECT`, `INSERT`, `UPDATE` ou `DELETE`) sobre dados pessoais ou transacionais ([Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Veículo](../entidades/veiculo.md), [Agendamento](../entidades/agendamento.md), `agendamento_servico`, [Notificação](../entidades/notificacao.md), [Telefone](../entidades/telefone.md) e `usuario_telefone`).[^seguranca] (localização: Seção 2, tabela RESUMO)

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
