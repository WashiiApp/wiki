---
type: Pendência
codigo: PEN-008
title: Política de cancelamento pelo cliente e escopo da comunicação em tempo real
description: Faltam regras de antecedência/restrição para cancelamento e definição técnica dos eventos em tempo real de RNF04.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Pergunta

1. Existe prazo mínimo de antecedência para o [Cliente](../atores/cliente.md) cancelar um agendamento ([RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md)) e em quais status o cancelamento ainda é permitido ([RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md))? Um agendamento já `concluído` pode ser alterado ou cancelado?
2. Em [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md), quais eventos exigem comunicação em tempo real entre cliente e lava-jato (apenas [Notificações](../entidades/notificacao.md), atualização de status de [Agendamento](../entidades/agendamento.md), disponibilidade de horários) e qual protocolo deve ser utilizado (WebSocket, SSE ou outro)?

# Onde surgiu

* [RF-014](../requisitos/rf-014-cancelamento-agendamento-cliente.md) e [RN-004](../regras-de-negocio/rn-004-ciclo-de-vida-agendamento.md) — não definem antecedência nem terminalidade de estados.
* [RNF-004](../requisitos/rnf-004-comunicacao-tempo-real.md) — cita "comunicação em tempo real entre clientes e lava-jatos" sem especificar protocolo nem eventos abrangidos.

# Opções

1. Tornar `concluído` e `cancelado` estados terminais, permitir cancelamento pelo cliente somente enquanto `agendado` (com ou sem janela de antecedência), e especificar WebSocket/STOMP (ou SSE) no Spring Boot para notificações e mudanças de status.
2. Permitir cancelamento a qualquer momento antes da conclusão sem restrição de antecedência e restringir tempo real apenas ao canal de notificações.

# Impacto

Define regras de transição de estado de [Agendamento](../entidades/agendamento.md) e requisitos arquiteturais do backend em [Spring Boot](../requisitos/rnf-001-backend-spring-boot.md).
