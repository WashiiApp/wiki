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
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Visão geral do domínio

O modelo conceitual do **Washii** organiza-se em torno do cadastro de contas ([Usuário](../entidades/usuario.md), especializada em [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md), com contatos normalizados em [Telefone](../entidades/telefone.md)), dos recursos de cada perfil ([Veículo](../entidades/veiculo.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Serviço](../entidades/servico.md) e [Customização de Serviço](../entidades/customizacao-servico.md)), e do núcleo operacional de [Agendamento](../entidades/agendamento.md), [Avaliação](../entidades/avaliacao.md) e [Notificação](../entidades/notificacao.md).[^minimundo] [^seguranca]

# Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    USUARIO ||--o| CLIENTE : "especializa"
    USUARIO ||--o| LAVA_JATO : "especializa"
    USUARIO }|--|{ TELEFONE : "possui (usuario_telefone)"
    CLIENTE ||--|{ VEICULO : "gerencia"
    LAVA_JATO ||--|{ DIA_DE_EXPEDIENTE : "possui"
    LAVA_JATO ||--|{ SERVICO : "oferece"
    SERVICO ||--|{ CUSTOMIZACAO_SERVICO : "customiza por categoria"
    LAVA_JATO ||--o{ AGENDAMENTO : "atende"
    VEICULO ||--o{ AGENDAMENTO : "associado a"
    AGENDAMENTO }|--|{ SERVICO : "contem (agendamento_servico)"
    AGENDAMENTO ||--o{ NOTIFICACAO : "origina"
    CLIENTE ||--o{ AVALIACAO : "publica"
    SERVICO ||--o{ AVALIACAO : "recebe"
    AGENDAMENTO ||--o{ AVALIACAO : "habilita (RN-007)"
```

# Catálogo de entidades e relacionamentos

| Entidade | Tabela física (PostgreSQL) | Papel no modelo | Principais relacionamentos |
|---|---|---|---|
| [Usuário](../entidades/usuario.md) | `usuario` | Conta base com autenticação (`auth.uid()`), contato e endereço básico | Especializa-se em [Cliente](../entidades/cliente.md) ou [Lava-jato](../entidades/lava-jato.md) (disjunção total); vincula-se a [Telefones](../entidades/telefone.md) via `usuario_telefone`. |
| [Telefone](../entidades/telefone.md) | `telefone` (+ `usuario_telefone`) | Número de telefone normalizado do usuário | Vincula-se a [Usuário](../entidades/usuario.md) via `usuario_telefone` (`id_usuario = auth.uid()`). |
| [Cliente](../entidades/cliente.md) | `cliente` | Perfil consumidor | Gerencia 1..N [Veículos](../entidades/veiculo.md); publica 0..N [Avaliações](../entidades/avaliacao.md). |
| [Lava-jato](../entidades/lava-jato.md) | `lava_jato` | Perfil estabelecimento prestador | Possui 1..N [Dias de Expediente](../entidades/dia-de-expediente.md); oferece 1..N [Serviços](../entidades/servico.md); atende 0..N [Agendamentos](../entidades/agendamento.md). |
| [Dia de Expediente](../entidades/dia-de-expediente.md) | `disponibilidade` (+ domínio `dias_semana`) | Janela semanal de funcionamento | Pertence a 1 [Lava-jato](../entidades/lava-jato.md). |
| [Veículo](../entidades/veiculo.md) | `veiculo` | Automóvel/moto do cliente | Pertence a 1 [Cliente](../entidades/cliente.md); associado a 0..N [Agendamentos](../entidades/agendamento.md). |
| [Serviço](../entidades/servico.md) | `servico` (+ domínio `categoria_servico`) | Item de catálogo do lava-jato | Oferecido por 1 [Lava-jato](../entidades/lava-jato.md); possui 1..N [Customizações de Serviço](../entidades/customizacao-servico.md); compõe N..M [Agendamentos](../entidades/agendamento.md) via `agendamento_servico`. |
| [Customização de Serviço](../entidades/customizacao-servico.md) | `categoria_veiculo_servico` (+ domínio `categoria_veiculo`) | Preço e duração por categoria de veículo | Pertence a 1 [Serviço](../entidades/servico.md). |
| [Agendamento](../entidades/agendamento.md) | `agendamento` (+ `agendamento_servico`) | Reserva de horário com preço e duração totais | Associa 1 [Veículo](../entidades/veiculo.md), 1..N [Serviços](../entidades/servico.md) e 1 [Lava-jato](../entidades/lava-jato.md); origina 0..N [Notificações](../entidades/notificacao.md). |
| [Avaliação](../entidades/avaliacao.md) | `avaliacao` | Feedback de serviço prestado | Vinculada a 1 [Cliente](../entidades/cliente.md), 1 [Serviço](../entidades/servico.md) e 1 [Agendamento](../entidades/agendamento.md) concluído ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)). |
| [Notificação](../entidades/notificacao.md) | `notificacao` | Comunicação vinculada ao agendamento | Pertence estritamente a 1 [Agendamento](../entidades/agendamento.md). |

# Observações e pendências conceituais

* **Normalização física confirmada em `seguranca.md`:** Telefones foram normalizados nas tabelas `telefone` e `usuario_telefone` ([Telefone](../entidades/telefone.md)), a customização de preço/duração confirmou-se em `categoria_veiculo_servico` ([Customização de Serviço](../entidades/customizacao-servico.md)), a associação N..M de serviços agendados em `agendamento_servico` e os domínios estáticos em `categoria_servico`, `categoria_veiculo` e `dias_semana`.[^seguranca] (localização: Seção 2 e Seção 3) Endereços básicos e completos permanecem modelados como atributos de [Usuário](../entidades/usuario.md) e [Lava-jato](../entidades/lava-jato.md) por ausência de tabela dedicada nas fontes.
* **Divergências em aberto:** Status `em andamento` em [Agendamento](../entidades/agendamento.md) ([PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)), múltiplos turnos em [Dia de Expediente](../entidades/dia-de-expediente.md) ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)), distinção entre `status ativo` e `soft delete` ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)), exclusão física vs `RNF-005` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)) e destino da coluna `senha` frente ao Supabase Auth ([PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md)).

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
