---
type: Síntese
title: Contratos de API REST do sistema Washii
description: Consolidação dos sete controllers REST, padrões transversais de autenticação e erro, confirmações de domínio e divergências identificadas.
tags: [sintese, api, rest, contratos, controllers, spring-boot]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Visão geral dos controllers

Os contratos da API REST do backend em [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md) organizam-se em sete controllers, utilizando identificadores `UUID`, timestamps ISO-8601 com sufixo `Z`, respostas de erro padronizadas (`StandardError`: `timestamp`, `status`, `error`, `message`, `path`) e integração com provedores externos de autenticação e armazenamento (`502 Bad Gateway` em falhas externas).

| Controller | Prefixo / Rotas principais | Autenticação atual | Fonte |
|---|---|---|---|
| `AuthController` | `POST /auth/register/cliente`, `/register/lava-jato`, `/login`, `/logout` | Públicas (registro/login); `logout` exige Bearer | [AuthController](../fontes/contrato-auth-controller.md) |
| `ClienteController` | `GET`/`PUT /clientes/{id}`, `PATCH .../foto-perfil`, CRUD `/clientes/{clienteId}/veiculos`, `GET /clientes/veiculos/placa/{placa}` | Exige `Authorization: Bearer <token>` em todas as rotas | [ClienteController](../fontes/contrato-cliente-controller.md) |
| `AgendamentoController` | `POST /agendamentos`, `GET /agendamentos`, `GET /agendamentos/{id}`, `PATCH .../cancelar`, `PATCH .../status` | Exige `Authorization: Bearer <token>` em todas as rotas | [AgendamentoController](../fontes/contrato-agendamento-controller.md) |
| `LavaJatoController` | `/lavajatos/{id}`, `/proximos`, `/expedientes`, `/servicos`, `/avaliacoes`, `/precos`, `/horarios-disponiveis` | Configuração atual deixa rotas públicas (com checagem condicional de token) | [LavaJatoController](../fontes/contrato-lava-jato-controller.md) |
| `NotificacaoController` | `GET /notificacoes/cliente/{clienteId}`, `GET /notificacoes/lava-jato/{lavaJatoId}`, `PATCH /notificacoes/{id}/ler` | Configuração atual deixa rotas públicas (com checagem condicional de token) | [NotificacaoController](../fontes/contrato-notificacao-controller.md) |
| `CategoriaServicoController` | `GET /categorias-servicos` | Pública | [CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md) |
| `CategoriaVeiculoController` | `GET /categorias-veiculos` | Pública | [CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md) |

# Confirmações ao domínio e requisitos

* **Chaves UUID e tipos físicos ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)):** Todos os endpoints usam `UUID` para chaves primárias e estrangeiras, `latitude`/`longitude` decimais, `titulo` textual em [Notificação](../entidades/notificacao.md), `preco` decimal e `duracao` em `"HH:mm:ss"`.
* **Campos do MER ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)):** Confirmam-se `cpf` (11 dígitos), nome dividido (`nome`/`sobrenome`, `primeiroNome`/`sobreNome`), `cep` em [Lava-jato](../entidades/lava-jato.md) e `lavaJatoId` obrigatório em `POST /agendamentos`.
* **Ciclo de vida e disponibilidade ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md), [PEN-015](../pendencias/pen-015-autenticacao-e-selecao-veiculo-consulta-disponibilidade.md)):** [Agendamento](../entidades/agendamento.md) adota apenas `AGENDADO`, `CANCELADO` e `CONCLUIDO`; a consulta de horários disponíveis (`GET /lavajatos/{id}/horarios-disponiveis`) é pública e recebe explicitamente `categoriaVeiculoId`.
* **Escala de avaliação e soft delete de veículo ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)):** `nivelSatisfacao` varia de `1` a `5`, e `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` marca o veículo como inativo.
* **Novos requisitos formalizados:** [RF-026](../requisitos/rf-026-autenticacao-gestao-sessao.md) (login/logout), [RF-027](../requisitos/rf-027-consultar-marcar-leitura-notificacoes.md) (consulta e leitura de notificações) e [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md) (atualização cadastral e upload de foto de perfil).

# Divergências e lacunas abertas

* **[PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md):** Rotas privadas de `LavaJatoController` e `NotificacaoController` expostas sem autenticação obrigatória; `POST .../avaliacoes` aceitando `clienteId` sem token; `500` sem token em `POST /auth/logout` e `PATCH .../servicos/{servicoId}/status`; e `400 Bad Request` no lugar de `403 Forbidden` em violações de titularidade.
* **[PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md):** `telefone` único textual em vez de [Telefone](../entidades/telefone.md) normalizado (`usuario_telefone`), ausência de `telefone`/`fotoPerfil` no registro, `email` validado mas não alterado em `PUT /clientes/{id}`, `VeiculoDTO` sem `id`/`ativo`, `AgendamentoCriadoResponse` sem `lavaJatoId`/`servicos` e criação de serviço sem customizações iniciais.
* **[PEN-024](../pendencias/pen-024-lacunas-endpoints-requisitos-contratos-api.md):** Ausência de `GET /dias-semana`, busca por localidade (`cidade`/`estado`), busca global de serviços por categoria, endpoints de `refresh`/recuperação de senha, `DELETE /clientes/{id}`, painel gerencial ([RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md)), mapas ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)) e tempo real ([RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md)).

[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
[^contrato-categoria-servico-controller]: [Contrato de API - CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)
[^contrato-categoria-veiculo-controller]: [Contrato de API - CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md)
