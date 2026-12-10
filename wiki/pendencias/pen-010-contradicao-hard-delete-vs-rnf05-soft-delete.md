---
type: Pendência
codigo: PEN-010
title: Contradição entre Hard Delete na segurança e RNF-005 (Soft Delete)
description: O documento de segurança libera DELETE físico em cinco tabelas, conflitando com a exigência geral de soft delete em RNF-005 e com a unicidade de avaliação em RN-007.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

1. O suporte explícito a [Hard delete](../glossario/hard-delete.md) (`GRANT DELETE`) em `agendamento_servico`, `telefone`, `usuario_telefone`, `avaliacao` e `categoria_veiculo_servico` deve ser formalizado como exceção documentada a [RNF-005](../requisitos/rnf-005-soft-delete.md), ou alguma dessas tabelas deve preservar histórico via [soft delete](../glossario/soft-delete.md)?
2. Em `agendamento_servico` e `categoria_veiculo_servico`, a exclusão física pode comprometer o histórico de [Agendamentos](../entidades/agendamento.md) passados ([RF-016](../requisitos/rf-016-historico-agendamentos-filtro-status.md)) ou relatórios gerenciais ([RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md))?
3. Em `avaliacao`, caso o cliente remova fisicamente ou edite (`UPDATE`/`DELETE`) uma [Avaliação](../entidades/avaliacao.md), ele pode publicar uma nova avaliação para o mesmo atendimento ou a vedação de duplicidade de [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) continua bloqueando reenvio?

# Onde surgiu

* [RNF-005](../requisitos/rnf-005-soft-delete.md) (`requisitos.md`, tabela RNF, linha RNF05) — determina implementar soft delete para preservar os registros originais e seus históricos, sem listar exceções.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2, subseção 3 e tabela `RESUMO`; Seção 3.B, 3.D, 3.E e 3.F) — habilita `DELETE` (Hard Delete) em `agendamento_servico`, `telefone`, `usuario_telefone`, `avaliacao` e `categoria_veiculo_servico` (além da inconsistência em `disponibilidade` registrada em [PEN-009](./pen-009-contradicao-delete-tabela-disponibilidade.md)).
* [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md) — impede duplicidade de feedback por atendimento, sem mencionar edição ou exclusão de avaliações.
* **Atualização via contratos REST ([ClienteController](../fontes/contrato-cliente-controller.md) e [LavaJatoController](../fontes/contrato-lava-jato-controller.md)):** `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` confirma soft delete explícito ("veículo marcado como inativo"), enquanto `LavaJatoController` expõe rotas `DELETE` em `lavajatos`, `expedientes`, `servicos`, `avaliacoes` e `precos` (sem detalhar se `lavajatos` e `servicos` aplicam exclusão física ou lógica).

# Opções

1. Formalizar em [RNF-005](../requisitos/rnf-005-soft-delete.md) quais entidades exigem obrigatoriamente soft delete (`usuario`, `cliente`, `lava_jato`, `servico`, `veiculo`, `agendamento`, `notificacao`) e quais admitem hard delete (contatos, tabelas associativas sob condição de agendamento não finalizado, e avaliações), definindo regra explícita sobre reavaliação após exclusão.
2. Revogar `DELETE` em tabelas com impacto histórico (`agendamento_servico`, `categoria_veiculo_servico` e/ou `avaliacao`), mantendo hard delete apenas em contatos (`telefone`, `usuario_telefone`) ou eliminando-o totalmente em favor de soft delete.

# Impacto

Afeta diretamente a integridade referencial do histórico de agendamentos e preços praticados, a confiabilidade da reputação dos lava-jatos ([Avaliação](../entidades/avaliacao.md)), os privilégios `GRANT` ([RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)) e a definição física discutida em [PEN-007](./pen-007-relacao-status-ativo-soft-delete.md).
