---
type: Pendência
codigo: PEN-023
title: Divergências estruturais entre contratos REST e modelo de domínio
description: Contratos REST divergem do modelo de domínio quanto a telefone único vs. normalizado, ausência de telefone/foto no registro, e-mail imutável no PUT, DTOs incompletos e criação de serviço sem preços.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Pergunta

1. **Telefone único vs. normalizado (`telefone` / `usuario_telefone`):** Os contratos de `ClienteController` e `LavaJatoController` expõem apenas um campo textual `telefone` no perfil (sem DDD separado, sem multiplicidade "um ou mais" de [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md) e sem endpoints de `telefone`). O modelo normalizado em [Telefone](../entidades/telefone.md) será adotado na API ou o domínio deve ser simplificado para um único campo `telefone`?
2. **Campos ausentes no registro inicial (`POST /auth/register/*`):** O cadastro inicial de cliente e lava-jato não recebe `telefone` nem `fotoPerfil`, divergindo de [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md). Ambos são de preenchimento posterior opcional via `PUT` e `PATCH .../foto-perfil`?
3. **Campo `email` no `PUT /clientes/{id}`:** Por que `PUT /clientes/{id}` exige e valida `email` no JSON se o service atual não o altera? O e-mail deve ser removido do payload de atualização ou efetivamente atualizado (sincronizando com o provedor de autenticação)?
4. **DTOs incompletos (`VeiculoDTO` e `AgendamentoCriadoResponse`):** `GET /clientes/{clienteId}/veiculos` retorna `VeiculoDTO` sem `id` e sem `ativo`, embora `PUT` e `DELETE` exijam `veiculoId` na rota e [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) dependa de `ativo`; além disso, `POST .../veiculos` recebe `categoria` como nome (ex.: `"CARRO"`), enquanto `AgendamentoController` e `LavaJatoController` usam `categoriaVeiculoId` (UUID). E `AgendamentoCriadoResponse` omite `lavaJatoId`, `servicos`, dados do veículo e nome do cliente necessários a [UC-015](../casos-de-uso/uc-015-consultar-agendamentos-do-dia.md) e [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md). Esses DTOs serão enriquecidos?
5. **Criação de serviço sem customizações:** Em `LavaJatoController`, `POST /lavajatos/{lavaJatoId}/servicos` cria o serviço sem preços por categoria (que só são adicionados depois via `POST .../precos`), divergindo de [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) (exigência de ao menos uma categoria de veículo no cadastro do serviço).

# Onde surgiu

* [Contrato de API - AuthController](../fontes/contrato-auth-controller.md) (`POST /auth/register/cliente` e `POST /auth/register/lava-jato`) — não inclui `telefone` nem `fotoPerfil`.
* [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md) — nota explícita sobre `email` no `PUT /clientes/{id}` e definição de `VeiculoDTO` sem `id`/`ativo` e com `categoria` textual.
* [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md) — `AgendamentoCriadoResponse` usado também em `GET /agendamentos/{id}` e `GET /agendamentos`.
* [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md) — `PUT /lavajatos/{id}` com `telefone` string e `POST .../servicos` sem lista de preços.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) e [Diagramas MER](../fontes/diagrama-mer.md) — modelam `telefone` (`ddd`, `numero`) e `usuario_telefone`.
* [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md) (Refatoração do Modelo de Dados e DTOs) — menciona `fotoPerfil` como `String` em `AtualizacaoLavaJatoRequest`, enquanto o contrato `PUT /lavajatos/{id}` em [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md) não expõe `fotoPerfil` no corpo de atualização cadastral (restringindo o envio a `PATCH /lavajatos/{id}/foto-perfil`).

# Opções

1. Evoluir os contratos REST (`VeiculoResponse` com `id` e `ativo` e uso consistente de `categoriaVeiculoId`; `AgendamentoResponse` detalhado; remoção ou sincronização real de `email` no `PUT`; endpoints dedicados ou lista para telefones, ou simplificação do MER para `telefone` único; e suporte opcional/obrigatório a customizações iniciais no `POST .../servicos`).
2. Atualizar [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) e [Telefone](../entidades/telefone.md) para refletir o modelo simplificado já implementado nos contratos, mantendo ajustes mínimos nos DTOs que bloqueiam o frontend (`id`/`ativo` em veículo e detalhes em agendamento).

# Impacto

Bloqueia fluxos do frontend que precisam de `veiculoId` para editar/desativar veículos, de `lavaJatoId`/`servicos` na listagem de agendamentos e de telefones múltiplos no modelo de dados ([Telefone](../entidades/telefone.md), [Veículo](../entidades/veiculo.md), [Agendamento](../entidades/agendamento.md), [Serviço](../entidades/servico.md)).
