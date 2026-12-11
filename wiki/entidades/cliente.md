---
type: Entidade
title: Cliente
description: Especialização de Usuário que possui nome completo, gerencia veículos, solicita agendamentos e avalia serviços.
tags: [entidade, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Descrição

Especialização de [Usuário](./usuario.md) que representa os clientes finais do sistema Washii, responsáveis por gerenciar seus [Veículos](./veiculo.md), solicitar [Agendamentos](./agendamento.md) e publicar [Avaliações](./avaliacao.md).[^minimundo] (localização: parágrafos 2, 4, 5 e 6)

No banco PostgreSQL (tabela `cliente`), não há acesso para `anon`; `SELECT`, `INSERT` e `UPDATE` são restritos estritamente ao próprio perfil autenticado (`id = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.A) Nos diagramas MER, `cliente` inclui o atributo `cpf` e divide o nome em `primeiro_nome` e `sobrenome` (em divergência com [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md); ver [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)), além de tipar `id` como `PK, FK INT` no modelo lógico em contraste com `UUID`/`auth.uid()` ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

Nos contratos REST (`AuthController` e `ClienteController`), confirmam-se o identificador `UUID`, a divisão em `nome`/`sobrenome` (no registro) e `primeiroNome`/`sobreNome` (em `ClienteResponse`/`PUT /clientes/{id}`), e a obrigatoriedade e unicidade do `cpf` com 11 dígitos numéricos (`409 Conflict` em duplicidade).[^contrato-auth-controller] [^contrato-cliente-controller] (localização: `AuthController` `POST /auth/register/cliente`; `ClienteController` seção Perfil) Os contratos adicionam `telefone` (string única em `ClienteResponse`/`PUT`) e `createdAt`/`updatedAt`, mas não oferecem endpoint de exclusão de conta de cliente ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md), [PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md)). Na camada de mídia ([RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md)), a foto de perfil herdada de [Usuário](./usuario.md) é classificada como **baixa leitura / baixa escrita** e armazenada no caminho `clientes/{id}/perfil.{ext}` no bucket público `fotos-perfil` (exposição da URL pública em [PEN-026](../pendencias/pen-026-privacidade-bucket-publico-e-ciclo-exclusao-fotos.md)).[^object-store] (localização: Baixa leitura / Baixa escrita e ClienteService/ClienteController)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador herdado de [Usuário](./usuario.md) (`PK, FK INT` no modelo lógico; `UUID`/`auth.uid()` em segurança; ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] [^seguranca] | Sim | explicita |
| nome completo / primeiro_nome e sobrenome | Nome civil completo em [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md); nos diagramas MER, atributo composto `nome` subdividido em `primeiro_nome` e `sobrenome` (`VARCHAR`); na API, `nome`/`sobrenome` no registro e `primeiroNome`/`sobreNome` no perfil.[^diagrama-mer] [^contrato-auth-controller] [^contrato-cliente-controller] (localização: Modelo Conceitual e Lógico; `AuthController`; `ClienteController`) | Sim | explicita |
| cpf | Cadastro de Pessoa Física (`VARCHAR` no modelo lógico; 11 dígitos numéricos e único nos contratos REST, ver [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md) e [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^diagrama-mer] [^contrato-auth-controller] [^contrato-cliente-controller] | Sim | explicita |

# Relacionamentos

* Um(a) Cliente é uma especialização total e disjunta de [Usuário](./usuario.md) (cardinalidade: 1 para 1).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 2; Modelo Conceitual BRMW)
* Um(a) Cliente gerencia [Veículo](./veiculo.md) (cardinalidade: `1` para `1..N` no minimundo e no modelo conceitual; `1` para `0..N` no modelo lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 4; relacionamento `possui` no Modelo Conceitual e ligação no Modelo Lógico)
* Um(a) Cliente solicita [Agendamento](./agendamento.md) indiretamente por meio de seus [Veículos](./veiculo.md) e diretamente como solicitante/cancelador ([RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md)).[^minimundo] (localização: parágrafo 6)
* Um(a) Cliente publica [Avaliação](./avaliacao.md) para serviços de agendamentos concluídos (cardinalidade: `1` para `0..N` nos diagramas MER; vínculo com agendamento ausente nos diagramas, ver [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^minimundo] [^regras-de-negocio] [^diagrama-mer] (localização: minimundo parágrafo 5; RN07; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
