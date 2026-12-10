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
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
---

# Visão geral do domínio

O modelo conceitual do **Washii** organiza-se em torno do cadastro de contas ([Usuário](../entidades/usuario.md), especializada de forma total e disjunta `(t, d)` em [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md), com contatos normalizados em [Telefone](../entidades/telefone.md)), dos recursos e domínios de apoio ([Veículo](../entidades/veiculo.md), [Categoria de Veículo](../entidades/categoria-veiculo.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Dia da Semana](../entidades/dia-da-semana.md), [Serviço](../entidades/servico.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Customização de Serviço](../entidades/customizacao-servico.md)), e do núcleo operacional de [Agendamento](../entidades/agendamento.md), [Avaliação](../entidades/avaliacao.md) e [Notificação](../entidades/notificacao.md).[^minimundo] [^seguranca] [^diagrama-mer]

# Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    USUARIO ||--o| CLIENTE : "especializa (t,d)"
    USUARIO ||--o| LAVA_JATO : "especializa (t,d)"
    USUARIO }|--|{ TELEFONE : "possui (usuario_telefone)"
    CLIENTE ||--|{ VEICULO : "possui"
    CATEGORIA_VEICULO ||--o{ VEICULO : "classifica"
    LAVA_JATO ||--|{ DIA_DE_EXPEDIENTE : "opera"
    DIA_DA_SEMANA ||--|{ DIA_DE_EXPEDIENTE : "referencia"
    LAVA_JATO ||--o{ SERVICO : "oferece"
    CATEGORIA_SERVICO ||--o{ SERVICO : "classifica"
    SERVICO ||--o{ CUSTOMIZACAO_SERVICO : "categoria_veiculo_servico"
    CATEGORIA_VEICULO ||--|{ CUSTOMIZACAO_SERVICO : "categoria_veiculo_servico"
    VEICULO ||--o{ AGENDAMENTO : "faz"
    AGENDAMENTO }|--|{ SERVICO : "contem (agendamento_servico)"
    AGENDAMENTO ||--o{ NOTIFICACAO : "dispara"
    CLIENTE ||--o{ AVALIACAO : "publica"
    SERVICO ||--o{ AVALIACAO : "recebe"
    AGENDAMENTO ||--o{ AVALIACAO : "habilita (RN-007; ausente no MER)"
    LAVA_JATO ||--o{ AGENDAMENTO : "atende (derivado; via servico no MER)"
```

# Catálogo de entidades e relacionamentos

| Entidade | Tabela física (PostgreSQL / BRMW) | Papel no modelo | Principais relacionamentos |
|---|---|---|---|
| [Usuário](../entidades/usuario.md) | `usuario` | Conta base com autenticação (`auth.uid()`), contato e endereço básico | Especializa-se em [Cliente](../entidades/cliente.md) ou [Lava-jato](../entidades/lava-jato.md) (disjunção total `(t, d)`); vincula-se a [Telefones](../entidades/telefone.md) via `usuario_telefone`. |
| [Telefone](../entidades/telefone.md) | `telefone` (+ `usuario_telefone`) | Número de telefone normalizado (`ddd`, `numero`) | Vincula-se a [Usuário](../entidades/usuario.md) via `usuario_telefone`. |
| [Cliente](../entidades/cliente.md) | `cliente` | Perfil consumidor (`primeiro_nome`, `sobrenome`, `cpf` no MER) | Gerencia [Veículos](../entidades/veiculo.md); publica 0..N [Avaliações](../entidades/avaliacao.md). |
| [Lava-jato](../entidades/lava-jato.md) | `lava_jato` | Perfil estabelecimento prestador (`fluxo_simultaneo`, endereço e coordenadas) | Opera [Dias de Expediente](../entidades/dia-de-expediente.md); oferece [Serviços](../entidades/servico.md); atende [Agendamentos](../entidades/agendamento.md) (via `servico` no MER). |
| [Dia da Semana](../entidades/dia-da-semana.md) | `dias_semana` / `dias_semanas` | Domínio de dias da semana (`nome`, `nome_curto`) | Referenciado por [Dias de Expediente](../entidades/dia-de-expediente.md). |
| [Dia de Expediente](../entidades/dia-de-expediente.md) | `disponibilidade` | Janela semanal de funcionamento (`hr_inicio`, `hr_termino`) | Pertence a 1 [Lava-jato](../entidades/lava-jato.md) e referencia 1 [Dia da Semana](../entidades/dia-da-semana.md). |
| [Categoria de Veículo](../entidades/categoria-veiculo.md) | `categoria_veiculo` | Domínio de porte/tipo de veículo (`nome`) | Classifica 0..N [Veículos](../entidades/veiculo.md); compõe [Customizações de Serviço](../entidades/customizacao-servico.md). |
| [Veículo](../entidades/veiculo.md) | `veiculo` | Automóvel/moto do cliente | Pertence a 1 [Cliente](../entidades/cliente.md) e 1 [Categoria de Veículo](../entidades/categoria-veiculo.md); associado a 0..N [Agendamentos](../entidades/agendamento.md). |
| [Categoria de Serviço](../entidades/categoria-servico.md) | `categoria_servico` | Domínio de classificação funcional de serviço (`nome`) | Classifica 0..N [Serviços](../entidades/servico.md). |
| [Serviço](../entidades/servico.md) | `servico` | Item de catálogo do lava-jato | Oferecido por 1 [Lava-jato](../entidades/lava-jato.md); classificado por [Categoria de Serviço](../entidades/categoria-servico.md); possui [Customizações de Serviço](../entidades/customizacao-servico.md); compõe [Agendamentos](../entidades/agendamento.md) via `agendamento_servico`. |
| [Customização de Serviço](../entidades/customizacao-servico.md) | `categoria_veiculo_servico` | Preço e duração por categoria de veículo | Associativa entre [Serviço](../entidades/servico.md) e [Categoria de Veículo](../entidades/categoria-veiculo.md). |
| [Agendamento](../entidades/agendamento.md) | `agendamento` (+ `agendamento_servico`) | Reserva de horário com preço, duração e status | Associa 1 [Veículo](../entidades/veiculo.md) e serviços via `agendamento_servico`; origina [Notificações](../entidades/notificacao.md). |
| [Avaliação](../entidades/avaliacao.md) | `avaliacao` (`avalicao` no lógico) | Feedback de serviço prestado (`Estrelas 1 a 5` no conceitual) | Vinculada a [Cliente](../entidades/cliente.md) e [Serviço](../entidades/servico.md) no MER; exige também vínculo com [Agendamento](../entidades/agendamento.md) concluído ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)). |
| [Notificação](../entidades/notificacao.md) | `notificacao` | Comunicação vinculada ao agendamento | Pertence estritamente a 1 [Agendamento](../entidades/agendamento.md). |

# Observações e pendências conceituais

* **Normalização física confirmada em `seguranca.md` e `diagrama-mer.md`:** Os diagramas BRMW confirmam as 15 tabelas descritas em `seguranca.md` (incluindo `telefone`, `usuario_telefone`, `categoria_veiculo_servico`, `agendamento_servico`, `categoria_servico`, `categoria_veiculo` e `dias_semana`/`dias_semanas`), detalhando ainda `ddd`/`numero` em [Telefone](../entidades/telefone.md) e a escala `Estrelas (1 a 5)` em [Avaliação](../entidades/avaliacao.md).[^seguranca] [^diagrama-mer] (localização: segurança Seções 2 e 3; Modelo Conceitual e Modelo Lógico BRMW)
* **Divergências e lacunas trazidas pelos diagramas MER:** Chaves `INT` vs `UUID` (`auth.uid()`), erros tipográficos/de tipagem no lógico (`notificacao.titulo INT`, `avalicao`, `idCLIENTE`/`idSERVICO`, `dias_semanas`, `coordenadas INT`, `usuario_telefone` com três colunas `PK`) em [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md); novos campos (`cpf`, `primeiro_nome`/`sobrenome`, `cep`) e ausência de `id_agendamento` em `avaliacao` e de `id_lavajato` em `agendamento` em [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md); e divergências de cardinalidade mínima entre conceitual, lógico e regras em [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md).
* **Demais divergências em aberto:** Status `em andamento` em [Agendamento](../entidades/agendamento.md) (ausente no `Enum` do conceitual e nos contratos REST, [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md)), múltiplos turnos e obrigatoriedade cadastral ([PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md)), distinção entre `status ativo` e `soft delete` ([PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)), exclusão física vs `RNF-005` ([PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md), [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md)) e destino da coluna `senha` (ausente nos diagramas MER, [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md)).
* **Alinhamentos e divergências trazidos pelos contratos REST:** Os sete controllers confirmam o uso de `UUID`, `cpf`, nome dividido, `cep`, `latitude`/`longitude`, `lavaJatoId` em `AgendamentoRequest` e escala `1–5` em `Avaliação`, adicionando timestamps `createdAt`/`updatedAt` em `Cliente` e `Notificação`, mas expõem `telefone` como campo textual único no perfil em vez da tabela normalizada [Telefone](../entidades/telefone.md) ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-auth-controller] [^contrato-cliente-controller] [^contrato-agendamento-controller] [^contrato-lava-jato-controller] [^contrato-notificacao-controller]

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-notificacao-controller]: [Contrato de API - NotificacaoController](../fontes/contrato-notificacao-controller.md)
