---
type: Requisito Não Funcional
codigo: RNF-005
codigo_original: RNF05
title: Implementar soft delete para preservação de histórico
description: O sistema deve implementar soft delete para preservar os registros originais no banco de dados e seus históricos.
tags: [requisito-nao-funcional, banco-de-dados, soft-delete, historico]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

O sistema deve implementar [soft delete](../glossario/soft-delete.md), a fim de preservar os registros originais no banco de dados e seus históricos.[^requisitos] (localização: tabela RNF, linha RNF05)

**Contradição registrada:** Enquanto `requisitos.md` exige soft delete de forma ampla, o documento de segurança concede permissão explícita de `DELETE` ([Hard delete](../glossario/hard-delete.md)) para o papel `authenticated` nas tabelas `agendamento_servico`, `telefone`, `usuario_telefone`, `avaliacao` e `categoria_veiculo_servico` (além de citar `DELETE` na política RLS de `disponibilidade`), mantendo sem `DELETE` apenas `usuario`, `cliente`, `lava_jato`, `servico`, `veiculo`, `agendamento` e `notificacao`.[^seguranca] (localização: Seção 2, subseções 2 e 3 e tabela RESUMO; Seção 3.B) Essa contradição foi aberta em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md) (e a divergência específica sobre `disponibilidade`, em [PEN-009](../pendencias/pen-009-contradicao-delete-tabela-disponibilidade.md)). Nos contratos REST, `DELETE /clientes/{clienteId}/veiculos/{veiculoId}` confirma explicitamente a inativação lógica do veículo, ao passo que `LavaJatoController` expõe rotas `DELETE` em `lavajatos`, `expedientes`, `servicos`, `avaliacoes` e `precos` sem explicitar se há soft ou hard delete em `lavajatos` e `servicos`.[^contrato-cliente-controller] [^contrato-lava-jato-controller] (localização: `ClienteController` seção Veículos; `LavaJatoController`)

# Critérios de aceitação

* Exclusões lógicas devem manter os registros históricos íntegros no banco de dados.
* A distinção ou equivalência entre o campo `status ativo` (`true`/`false`) e o mecanismo de soft delete está aberta em [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md).
* As exceções de [Hard delete](../glossario/hard-delete.md) especificadas em `seguranca.md` aguardam definição humana em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

# Rastreabilidade

* Relacionado a [RF-006](./rf-006-gerenciamento-veiculos-cliente.md), [RF-016](./rf-016-historico-agendamentos-filtro-status.md), [RNF-003](./rnf-003-banco-postgresql.md), [RNF-006](./rnf-006-controle-privilegios-grant-revoke.md), [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) e [RN-007](../regras-de-negocio/rn-007-elegibilidade-avaliacao.md).
* Envolve potencialmente todas as entidades persistidas, em especial [Usuário](../entidades/usuario.md), [Veículo](../entidades/veiculo.md), [Serviço](../entidades/servico.md), [Agendamento](../entidades/agendamento.md), [Avaliação](../entidades/avaliacao.md), [Customização de Serviço](../entidades/customizacao-servico.md) e [Telefone](../entidades/telefone.md).

[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^contrato-cliente-controller]: [Contrato de API - ClienteController](../fontes/contrato-cliente-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
