---
type: Pendência
codigo: PEN-018
title: Novos campos e lacunas estruturais nos diagramas MER (CPF, nome dividido, CEP, avaliação e lava-jato)
description: Os diagramas MER introduzem CPF e divisão de nome em cliente, CEP apenas no lógico, mas omitem vínculo de avaliação com agendamento e FK direta de lava_jato em agendamento.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: uc17, resource: /fontes/uc17-avaliar-servico-realizado.md, title: Caso de Uso UC17 - Avaliar Serviço Realizado }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Pergunta

1. O atributo `cpf` (`VARCHAR`) presente nos diagramas para [Cliente](../entidades/cliente.md) passa a ser obrigatório no cadastro de clientes (exigindo inclusão em [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md) e regra de validação/unicidade análoga a [RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md))? E o nome do cliente será armazenado em dois campos (`primeiro_nome` e `sobrenome`) ou em campo único (`nome completo`)?
2. O atributo `cep` (`VARCHAR`), presente apenas no Modelo Lógico de [Lava-jato](../entidades/lava-jato.md) e ausente no Modelo Conceitual, é obrigatório no endereço completo ([RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md))?
3. A entidade/tabela [Avaliação](../entidades/avaliacao.md) (`avaliacao`/`avalicao`) terá adição do relacionamento/chave estrangeira `id_agendamento` (ausente nos dois diagramas MER) para viabilizar [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) (elegibilidade por agendamento concluído e vedação de duplicidade por atendimento)?
4. A tabela [Agendamento](../entidades/agendamento.md) permanecerá sem chave estrangeira direta para [Lava-jato](../entidades/lava-jato.md) (derivando o estabelecimento por meio de `agendamento_servico` -> `servico` -> `lava_jato`, o que exige regra impedindo serviços de lava-jatos distintos no mesmo agendamento), ou deve incluir `id_lavajato` diretamente (simplificando também políticas RLS em [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e validações de [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md))?

# Onde surgiu

* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — `cliente` traz `cpf`, `primeiro_nome` e `sobrenome`; `lava_jato` traz `cep` apenas no lógico; `avaliacao`/`avalicao` liga-se apenas a `cliente` e `servico`; e `agendamento` liga-se apenas a `veiculo`, `notificacao` e `agendamento_servico`.
* [RF-005](../requisitos/rf-005-cadastro-nome-cliente.md) e [Minimundo](../fontes/minimundo.md) (parágrafo 2) — citam apenas `nome completo` para [Cliente](../entidades/cliente.md), sem mencionar `cpf`.
* [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) e [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) — exigem vínculo entre avaliação e agendamento concluído para impedir avaliações sem atendimento concluído ou duplicadas para o mesmo agendamento.
* [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md), [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md) — associam diretamente cada agendamento a um único lava-jato.
* **Atualização via contratos REST:**
  * Itens 1 e 2 confirmados na API: [AuthController](../fontes/contrato-auth-controller.md) e [ClienteController](../fontes/contrato-cliente-controller.md) exigem `cpf` (11 dígitos, único) e nome dividido (`nome`/`sobrenome` no registro e `primeiroNome`/`sobreNome` no perfil), além de `cep` obrigatório em [Lava-jato](../entidades/lava-jato.md); também adicionam `createdAt`/`updatedAt` em `ClienteResponse` e `createdAt` em `NotificacaoResponse` ([NotificacaoController](../fontes/contrato-notificacao-controller.md)).
  * Item 3: [LavaJatoController](../fontes/contrato-lava-jato-controller.md) (`GET`/`POST .../avaliacoes`) também omite `agendamentoId` e retorna `409 Conflict` indicando que o cliente já avaliou o serviço (sem diferenciar múltiplos agendamentos).
  * Item 4 confirmado na API: [AgendamentoController](../fontes/contrato-agendamento-controller.md) (`POST /agendamentos`) exige `lavaJatoId` diretamente em `AgendamentoRequest`.

# Opções

1. Confirmar `cpf` (com regra de validação/unicidade), `primeiro_nome`/`sobrenome` e `cep` no escopo dos requisitos, adicionar `id_agendamento` (e `UNIQUE(id_agendamento, id_servico)`) em `avaliacao`, e adicionar `id_lavajato` em `agendamento` (ou regra explícita de estabelecimento único em `agendamento_servico`).
2. Remover `cpf` de `cliente` caso não haja requisito funcional/LGPD que o justifique, manter `id_lavajato` derivado via `servico`, mas ainda assim incluir `id_agendamento` em `avaliacao` para não quebrar [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md).

# Impacto

Afeta o escopo cadastral e de privacidade/LGPD de [Cliente](../entidades/cliente.md), a integridade referencial de [Avaliação](../entidades/avaliacao.md) (sem `id_agendamento`, não é possível implementar [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) nem os fluxos de [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md)) e o desempenho/integridade das consultas e políticas RLS de [Agendamento](../entidades/agendamento.md).
