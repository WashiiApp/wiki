---
type: Pendência
codigo: PEN-019
title: Divergências de cardinalidade mínima entre Modelo Conceitual, Modelo Lógico e Regras de Negócio
description: O Modelo Conceitual, o Modelo Lógico e o Minimundo/RN divergem sobre cardinalidades mínimas (0 vs 1) em seis relacionamentos do domínio.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
---

# Pergunta

Como devem ser consolidadas as cardinalidades mínimas (participação obrigatória `1` vs opcional `0`) nos seguintes relacionamentos em que os diagramas MER e as fontes textuais divergem?

1. [Cliente](../entidades/cliente.md) -> [Veículo](../entidades/veiculo.md): `(1, n)` no Modelo Conceitual e no Minimundo vs `(0, n)` no Modelo Lógico (pode existir cliente recém-cadastrado sem veículos ainda?).
2. [Lava-jato](../entidades/lava-jato.md) -> [Dia de Expediente](../entidades/dia-de-expediente.md): `(1, n)` no Modelo Conceitual e no Minimundo vs `(0, n)` no Modelo Lógico (pode existir lava-jato recém-cadastrado antes de configurar seu expediente?).
3. [Lava-jato](../entidades/lava-jato.md) -> [Serviço](../entidades/servico.md): `(0, n)` nos modelos Conceitual e Lógico vs `1..N` no Minimundo.
4. [Agendamento](../entidades/agendamento.md) -> [Notificação](../entidades/notificacao.md): `(1, n)` no Modelo Conceitual vs `(0, n)` no Modelo Lógico e no Minimundo.
5. [Serviço](../entidades/servico.md) -> [Customização de Serviço](../entidades/customizacao-servico.md): `(0, n)` nos modelos Conceitual e Lógico vs mínimo `1` categoria obrigatória no cadastro segundo [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) e [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md).
6. [Agendamento](../entidades/agendamento.md) -> [Serviço](../entidades/servico.md) (`agendamento_servico`): `(0, n)` no Modelo Lógico (permitiria agendamento sem serviços no banco) vs `(1, n)` em `servico` no Conceitual e mínimo `1` serviço exigido por [RF-010](../requisitos/rf-010-solicitacao-agendamento.md) e pelo Minimundo.

# Onde surgiu

* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Conceitual e Modelo Lógico BRMW) — comparação direta entre as cardinalidades anotadas nas linhas de relacionamento dos dois diagramas.
* [Minimundo](../fontes/minimundo.md) (parágrafos 3 a 7), [RF-010](../requisitos/rf-010-solicitacao-agendamento.md), [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) e [UC-006](../casos-de-uso/uc-006-gerenciar-servicos.md).

# Opções

1. Adotar `(0, n)` no banco relacional para permitir fluxos de cadastro em etapas (cliente antes de veículo; lava-jato antes de expediente/serviços; agendamento antes de notificações) e garantir por validação transacional na aplicação (Spring Boot) as obrigatoriedades de negócio (ao menos 1 serviço por agendamento e ao menos 1 categoria customizada por serviço em [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md)).
2. Alinhar o Modelo Conceitual e o Modelo Lógico exatamente às regras atuais (exigindo `1..N` onde houver regra de negócio e `0..N` onde a entidade nasce antes dos filhos).

# Impacto

Impacta a ordem obrigatória de telas/fluxos de onboarding de clientes e lava-jatos, as validações transacionais no backend ([RNF-001](../requisitos/rnf-001-backend-spring-boot.md)) e a consistência documental entre os modelos conceitual e lógico.
