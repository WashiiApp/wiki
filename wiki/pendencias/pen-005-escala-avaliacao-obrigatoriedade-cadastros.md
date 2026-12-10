---
type: Pendência
codigo: PEN-005
title: Escala de avaliação, obrigatoriedade cadastral e múltiplos turnos
description: Detalhes não especificados sobre escala de satisfação, obrigatoriedade de foto de perfil, unicidade de placa e turnos/feriados no expediente.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: uc05, resource: /fontes/uc05-gerenciar-veiculos.md, title: Caso de Uso UC05 - Gerenciar Veículos }
  - { id: uc17, resource: /fontes/uc17-avaliar-servico-realizado.md, title: Caso de Uso UC17 - Avaliar Serviço Realizado }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

1. Qual é a escala e tipo de dado de `nível de satisfação` na [Avaliação](../entidades/avaliacao.md) (ex.: inteiro de 1 a 5 estrelas, ou enumeração)?
2. A `foto de perfil` em [Usuário](../entidades/usuario.md) ([RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md)) é realmente obrigatória no cadastro inicial ou opcional?
3. A `placa` do [Veículo](../entidades/veiculo.md) ([RF-007](../requisitos/rf-007-dados-veiculo.md)) deve seguir validação de formato (padrão Brasil/Mercosul) e unicidade global ou por cliente?
4. Um [Lava-jato](../entidades/lava-jato.md) pode cadastrar múltiplos intervalos no mesmo dia da semana em [Dia de Expediente](../entidades/dia-de-expediente.md) (ex.: pausa de almoço) ou exceções para feriados ([RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RN-003](../regras-de-negocio/rn-003-restricao-horario-expediente.md))?

# Onde surgiu

* [Minimundo](../fontes/minimundo.md) (parágrafos 2, 3, 4 e 5) e [RF-002](../requisitos/rf-002-cadastro-informacoes-basicas-usuario.md), [RF-004](../requisitos/rf-004-cadastro-dias-expediente.md), [RF-007](../requisitos/rf-007-dados-veiculo.md), [RF-018](../requisitos/rf-018-avaliacao-servicos-cliente.md).
* [UC-005](../casos-de-uso/uc-005-gerenciar-veiculos.md) (`EX02`) — confirma impedimento de placa duplicada ("Este veículo já está cadastrado no sistema"), ainda sem explicitar formato ou se a unicidade é global ou por cliente.
* [UC-017](../casos-de-uso/uc-017-avaliar-servico-realizado.md) (Seção 5 passo 6) — menciona "conforme a escala definida pelo sistema", mantendo em aberto a definição da escala da nota.
* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — o modelo conceitual anota explicitamente `Estrelas (1 a 5)` para `nivel_satisfacao` em [Avaliação](../entidades/avaliacao.md), e o modelo lógico tipa a coluna como `INT`, oferecendo resposta proposta no MER para o item 1 (aguardando confirmação humana).
* **Atualização parcial via contratos REST ([AuthController](../fontes/contrato-auth-controller.md), [ClienteController](../fontes/contrato-cliente-controller.md) e [LavaJatoController](../fontes/contrato-lava-jato-controller.md)):**
  * Item 1 confirmado nos contratos: `POST .../avaliacoes` valida `nivelSatisfacao` inteiro na faixa `1–5`.
  * Item 2 esclarecido na API: `POST /auth/register/cliente` e `POST /auth/register/lava-jato` **não** solicitam `fotoPerfil` no cadastro inicial, sendo o envio feito posteriormente via `PATCH .../foto-perfil` ([PEN-023](./pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).
  * Item 3: `ClienteController` (`POST`/`PUT .../veiculos`) retorna `409 Conflict` para placa duplicada e `400` para placa inválida, sem especificar a regex nem se a unicidade é global ou por cliente.
  * Item 4: `POST`/`PUT /lavajatos/{id}/expedientes` aceita lista de `ExpedienteRequest`, mas sem explicitar restrição de múltiplos turnos por dia ou feriados.

# Opções

1. Definir escala `1..5` para avaliação, tornar `foto de perfil` opcional com avatar padrão, validar placa por regex sem unicidade global (ou unicidade entre veículos ativos do mesmo cliente), e permitir 1 ou mais turnos por dia da semana.
2. Manter foto obrigatória no cadastro e restringir expediente a um único par início/término por dia da semana.

# Impacto

Afeta validações de entrada, restrições de unicidade no banco ([PostgreSQL](../requisitos/rnf-003-banco-postgresql.md)) e cardinalidade de [Dia de Expediente](../entidades/dia-de-expediente.md).
