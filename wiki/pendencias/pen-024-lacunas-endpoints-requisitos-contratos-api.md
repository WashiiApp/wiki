---
type: Pendência
codigo: PEN-024
title: Lacunas de endpoints nos contratos REST frente aos requisitos do sistema
description: Os 7 contratos REST não cobrem listagem de dias da semana, busca por localidade/categoria de serviço, refresh/recuperação de senha, exclusão de cliente, painel gerencial, mapas nem tempo real.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-10T17:10:00-03:00 }
verified: []
sources:
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: uc19, resource: /fontes/uc19-gerar-relatorios-operacionais.md, title: Caso de Uso UC19 - Gerar Relatórios Operacionais }
---

# Pergunta

Os requisitos e fluxos abaixo, presentes nas especificações do projeto mas ausentes nos 7 contratos de controller ingeridos, serão implementados em novos endpoints/serviços ou terão seu escopo reduzido?

1. **Dias da Semana:** `POST` e `PUT /lavajatos/{id}/expedientes` exigem `diaSemanaId` (UUID), porém não há endpoint `GET /dias-semana` (equivalente a `GET /categorias-servicos` e `GET /categorias-veiculos`).
2. **Buscas por localidade e por categoria de serviço:** `GET /lavajatos/proximos` cobre apenas busca por coordenadas (`latitude`/`longitude`), sem busca textual por `cidade`/`estado` ([RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md)); e `GET /categorias-servicos` apenas lista categorias, sem endpoint global de pesquisa de serviços por categoria entre estabelecimentos ([RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md)).
3. **Sessão e conta do cliente:** `POST /auth/login` devolve `refresh_token`, mas não existe endpoint de renovação de token (`refresh`) nem de recuperação/alteração de senha ([PEN-006](../pendencias/pen-006-notificacoes-automaticas-manuais-autenticacao.md)); tampouco existe `DELETE /clientes/{id}` simétrico a `DELETE /lavajatos/{id}`.
4. **Relatórios operacionais, mapas e tempo real:** Não há endpoints nos contratos atuais para o painel gerencial de relatórios ([RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) / [UC-019](../casos-de-uso/uc-019-gerar-relatorios-operacionais.md)), integração com mapas/rotas ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)) ou canal em tempo real ([RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md)).

# Onde surgiu

* [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md) — exige `diaSemanaId` em `/expedientes` e oferece apenas `/lavajatos/proximos` e `/lavajatos/{id}/servicos`.
* [Contrato de API - AuthController](../fontes/contrato-auth-controller.md) — devolve `refresh_token` sem endpoint de renovação ou recuperação de senha.
* [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md) — não prevê `DELETE /clientes/{id}`.
* [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md), [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md), [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) e [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md).

# Opções

1. Criar os controllers/endpoints faltantes (`DiaSemanaController`, filtros de busca por cidade/categoria, `/auth/refresh`, `/clientes/{id}` `DELETE`, `RelatorioController` e canal WebSocket/SSE) e documentar o consumo direto de mapas no frontend ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)).
2. Reduzir formalmente o escopo da API aos endpoints atuais, registrando eventuais delegações ao frontend/Supabase Auth (ex.: refresh/recuperação de senha e rotas em mapas).

# Impacto

Sem `GET /dias-semana`, o cliente da API não descobre os UUIDs válidos de [Dia da Semana](../entidades/dia-da-semana.md) para configurar o expediente; e os requisitos [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md), [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md) e [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md) ficam sem cobertura completa nos contratos atuais.
