---
type: Fonte
title: Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii
description: Documentação visual em BRMW do Modelo Conceitual e do Modelo Lógico do banco de dados do sistema Washii.
categoria: outro
arquivo_original: raw/diagrama-mer.md
tags: [fonte, diagrama, mer, modelo-conceitual, modelo-logico, brmw]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/diagrama-mer.md), que referencia as duas imagens geradas no **brModelo Web (BRMW)**:

![[../../raw/assets/modelo_conceitual.jpg]]
* [Modelo Conceitual (imagem)](../../raw/assets/modelo_conceitual.jpg) — cabeçalho `26/08/2026, 21:32` (`Conceptual model - BRMW`).
![[../../raw/assets/modelo_logico.jpg]]
* [Modelo Lógico (imagem)](../../raw/assets/modelo_logico.jpg) — cabeçalho `26/08/2026, 21:56` (`Logic model - BRMW`).

# Resumo

Os diagramas consolidam a modelagem de dados do sistema **Washii** em 15 entidades/tabelas relacionais:

1. **Núcleo de Usuários e Contato**: [Usuário](../entidades/usuario.md) (`usuario`) com especialização total e disjunta `(t, d)` em [Cliente](../entidades/cliente.md) (`cliente`) e [Lava-jato](../entidades/lava-jato.md) (`lava_jato`), além de [Telefone](../entidades/telefone.md) (`telefone`) associado via `usuario_telefone`.
2. **Expediente, Catálogo e Domínios**: [Dia de Expediente](../entidades/dia-de-expediente.md) (`disponibilidade`), [Dia da Semana](../entidades/dia-da-semana.md) (`dias_semana` no conceitual / `dias_semanas` no lógico), [Serviço](../entidades/servico.md) (`servico`), [Categoria de Serviço](../entidades/categoria-servico.md) (`categoria_servico`), [Categoria de Veículo](../entidades/categoria-veiculo.md) (`categoria_veiculo`) e [Customização de Serviço](../entidades/customizacao-servico.md) (`categoria_veiculo_servico`).
3. **Veículos e Operação**: [Veículo](../entidades/veiculo.md) (`veiculo`), [Agendamento](../entidades/agendamento.md) (`agendamento` e associativa `agendamento_servico`), [Notificação](../entidades/notificacao.md) (`notificacao`) e [Avaliação](../entidades/avaliacao.md) (`avaliacao` no conceitual / grafada `avalicao` no lógico).

Principais esclarecimentos e divergências identificados em relação às fontes textuais:

* **Novos detalhes confirmados**: detalhamento de [Telefone](../entidades/telefone.md) (`ddd`, `numero`), inclusão de `cpf` e divisão do nome em `primeiro_nome`/`sobrenome` em [Cliente](../entidades/cliente.md), `cep` no modelo lógico de [Lava-jato](../entidades/lava-jato.md), enumeração `Enum (agendado, concluído ou cancelado)` em `status_agendamento` (sem `em andamento`) e escala `Estrelas (1 a 5)` para `nivel_satisfacao` em [Avaliação](../entidades/avaliacao.md).
* **Incompatibilidades técnicas e estruturais**: todas as chaves PK/FK do modelo lógico estão tipadas como `INT` (conflitando com `UUID`/`auth.uid()` de [Segurança](./seguranca.md)); `avaliacao`/`avalicao` não possui vínculo com `agendamento` ([RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md)); `agendamento` não tem FK direta para `lava_jato`; `lava_jato.coordenadas` aparece como `INT` único; `notificacao.titulo` aparece como `INT`; e há divergências de cardinalidade mínima entre os dois diagramas.

# Páginas criadas ou enriquecidas

* **Entidades criadas**: [Categoria de Veículo](../entidades/categoria-veiculo.md), [Categoria de Serviço](../entidades/categoria-servico.md) e [Dia da Semana](../entidades/dia-da-semana.md).
* **Entidades atualizadas**: [Usuário](../entidades/usuario.md), [Telefone](../entidades/telefone.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [Dia de Expediente](../entidades/dia-de-expediente.md), [Veículo](../entidades/veiculo.md), [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md), [Agendamento](../entidades/agendamento.md), [Notificação](../entidades/notificacao.md) e [Avaliação](../entidades/avaliacao.md).
* **Sínteses atualizadas**: [Modelo Conceitual](../sinteses/modelo-conceitual.md) e [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
* **Pendências abertas ou atualizadas**: [PEN-001](../pendencias/pen-001-status-em-andamento-agendamento.md), [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md), [PEN-011](../pendencias/pen-011-integracao-spring-boot-supabase-auth-rls.md), [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md), [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md), [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md) e [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md).
