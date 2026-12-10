---
type: Síntese
title: Modelo Conceitual do sistema Washii
description: Consolidação das entidades, atributos, relacionamentos e cardinalidades extraídos do minimundo e refinados pelas regras de negócio e requisitos.
tags: [sintese, modelo-conceitual, entidades, er]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
---

# Visão geral do domínio

O modelo conceitual do **Washii** organiza-se em torno do cadastro de contas ([Usuário](../entidades/usuario.md), especializada em [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md)), dos recursos de cada perfil ([Veículo](../entidades/veiculo.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md) e [Customização de Serviço](../entidades/customizacao-servico.md)), e do núcleo operacional de [Agendamento](../entidades/agendamento.md), [Avaliação](../entidades/avaliacao.md) e [Notificação](../entidades/notificacao.md).[^minimundo]

# Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    USUARIO ||--o| CLIENTE : "especializa"
    USUARIO ||--o| LAVA_JATO : "especializa"
    CLIENTE ||--|{ VEICULO : "gerencia"
    LAVA_JATO ||--|{ DIA_DE_EXPEDIENTE : "possui"
    LAVA_JATO ||--|{ SERVICO : "oferece"
    SERVICO ||--|{ CUSTOMIZACAO_SERVICO : "customiza por categoria"
    LAVA_JATO ||--o{ AGENDAMENTO : "atende"
    VEICULO ||--o{ AGENDAMENTO : "associado a"
    AGENDAMENTO }|--|{ SERVICO : "contem"
    AGENDAMENTO ||--o{ NOTIFICACAO : "origina"
    CLIENTE ||--o{ AVALIACAO : "publica"
    SERVICO ||--o{ AVALIACAO : "recebe"
    AGENDAMENTO ||--o{ AVALIACAO : "habilita (RN-007)"
```

# Catálogo de entidades e relacionamentos

| Entidade | Papel no modelo | Principais relacionamentos |
|---|---|---|
| [Usuário](../entidades/usuario.md) | Conta base com autenticação, contato e endereço básico | Especializa-se em [Cliente](../entidades/cliente.md) ou [Lava-jato](../entidades/lava-jato.md) (disjunção total). |
| [Cliente](../entidades/cliente.md) | Perfil consumidor | Gerencia 1..N [Veículos](../entidades/veiculo.md); publica 0..N [Avaliações](../entidades/avaliacao.md). |
| [Lava-jato](../entidades/lava-jato.md) | Perfil estabelecimento prestador | Possui 1..N [Dias de Expediente](../entidades/dia-de-expediente.md); oferece 1..N [Serviços](../entidades/servico.md); atende 0..N [Agendamentos](../entidades/agendamento.md). |
| [Dia de Expediente](../entidades/dia-de-expediente.md) | Janela semanal de funcionamento | Pertence a 1 [Lava-jato](../entidades/lava-jato.md). |
| [Veículo](../entidades/veiculo.md) | Automóvel/moto do cliente | Pertence a 1 [Cliente](../entidades/cliente.md); associado a 0..N [Agendamentos](../entidades/agendamento.md). |
| [Serviço](../entidades/servico.md) | Item de catálogo do lava-jato | Oferecido por 1 [Lava-jato](../entidades/lava-jato.md); possui 1..N [Customizações de Serviço](../entidades/customizacao-servico.md); compõe N..M [Agendamentos](../entidades/agendamento.md). |
| [Customização de Serviço](../entidades/customizacao-servico.md) | Preço e duração por categoria de veículo (`origem: derivada`) | Pertence a 1 [Serviço](../entidades/servico.md). |
| [Agendamento](../entidades/agendamento.md) | Reserva de horário com preço e duração totais | Associa 1 [Veículo](../entidades/veiculo.md), 1..N [Serviços](../entidades/servico.md) e 1 [Lava-jato](../entidades/lava-jato.md); origina 0..N [Notificações](../entidades/notificacao.md). |
| [Avaliação](../entidades/avaliacao.md) | Feedback de serviço prestado | Vinculada a 1 [Cliente](../entidades/cliente.md), 1 [Serviço](../entidades/servico.md) e 1 [Agendamento](../entidades/agendamento.md) concluído ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)). |
| [Notificação](../entidades/notificacao.md) | Comunicação vinculada ao agendamento | Pertence estritamente a 1 [Agendamento](../entidades/agendamento.md). |

# Observações e pendências conceituais

* **Telefones e endereços:** No minimundo, "um ou mais telefones", "endereço básico (cidade e estado)" e "endereço completo" são descritos como informações de [Usuário](../entidades/usuario.md) e [Lava-jato](../entidades/lava-jato.md); mantiveram-se como atributos dessas entidades na análise conceitual, podendo ser normalizados no projeto lógico/físico.
* **Divergências em aberto:** Status `em andamento` em [Agendamento](../entidades/agendamento.md) ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)), múltiplos turnos em [Dia de Expediente](../entidades/dia-de-expediente.md) ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)) e distinção entre `status ativo` e `soft delete` ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)).

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
