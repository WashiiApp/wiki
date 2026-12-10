---
type: Caso de Uso
codigo: UC-019
codigo_original: UC19
title: Gerar Relatórios Operacionais
description: Permite que o Lava-jato configure filtros, visualize indicadores operacionais e financeiros consolidados, exporte relatórios em PDF ou CSV e salve filtros favoritos.
tags: [caso-de-uso, relatorios, painel-gerencial, lava-jato]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc19, resource: /fontes/uc19-gerar-relatorios-operacionais.md, title: Caso de Uso UC19 - Gerar Relatórios Operacionais }
---

# Ator

* Principal: [Lava-jato](../atores/lava-jato.md)
* Secundários: Nenhum.[^uc19] (localização: Seção 2)

# Objetivo

Permitir que o [Lava-jato](../atores/lava-jato.md) configure filtros e gere relatórios operacionais e financeiros consolidados sobre seus agendamentos, serviços e avaliações para apoio gerencial (detalhando o escopo anteriormente em aberto em [PEN-003](../pendencias/pen-003-escopo-painel-gerencial-relatorios.md)).[^uc19] (localização: Seção 1 - Resumo)

# Pré-condições

* O lava-jato deve estar devidamente cadastrado e autenticado no sistema.
* Deve existir ao menos um agendamento registrado no período consultado para exibição de dados (caso contrário, exibe relatório vazio).[^uc19] (localização: Seção 3)

# Fluxo principal

1. O lava-jato acessa a área de relatórios.
2. O sistema exibe as opções de filtro: período (data inicial e final), status do agendamento, serviço específico e categoria de veículo.
3. O lava-jato define o período desejado e, opcionalmente, os demais filtros.
4. O lava-jato confirma a geração do relatório.
5. O sistema valida os filtros informados (a fonte referencia incorretamente `RN05`, que em `regras-de-negocio.md` trata de veículo ativo; ver [PEN-013](../pendencias/pen-013-referencias-incorretas-rn-e-limite-periodo-relatorios.md)).
6. O sistema consulta os agendamentos, serviços associados e avaliações correspondentes aos filtros aplicados.
7. O sistema calcula os indicadores agregados: faturamento total, quantidade de agendamentos por status, serviços mais solicitados, taxa de cancelamento e nota média de avaliação no período.
8. O sistema exibe o relatório consolidado com os indicadores e detalhamento tabular dos agendamentos considerados.
9. O sistema oferece a opção de exportar o relatório gerado.[^uc19] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Exportar relatório):** Após o passo 8, o lava-jato seleciona "Exportar", escolhe o formato (`PDF` ou `CSV`) e o sistema gera e disponibiliza o arquivo para download.[^uc19] (localização: Seção 6, FA01)
* **FA02 (Salvar configuração de filtro como favorita):** Após o passo 3, o lava-jato salva a combinação de filtros com um nome como modelo favorito, exibido como atalho na área de relatórios (persistência ainda não modelada em `requisitos.md` ou `seguranca.md`, ver [PEN-016](../pendencias/pen-016-terminologia-status-realizado-notificacao-avaliacao-e-filtros-favoritos.md)).[^uc19] (localização: Seção 6, FA02)

# Fluxos de exceção

* **EX01 (Período inválido):** No passo 5, se a data inicial for posterior à data final, o sistema impede a geração e solicita correção (a fonte cita incorretamente `RN05`, ver [PEN-013](../pendencias/pen-013-referencias-incorretas-rn-e-limite-periodo-relatorios.md)).[^uc19] (localização: Seção 7, EX01)
* **EX02 (Nenhum dado encontrado no período):** No passo 6, se não houver agendamentos para os filtros aplicados, o sistema exibe indicadores zerados e informa ausência de dados.[^uc19] (localização: Seção 7, EX02)
* **EX03 (Período excede o limite máximo permitido):** No passo 5, se o intervalo exceder o limite máximo permitido (valor não definido na fonte; cita incorretamente `RN05`, ver [PEN-013](../pendencias/pen-013-referencias-incorretas-rn-e-limite-periodo-relatorios.md)), o sistema impede a geração e sugere reduzir o período.[^uc19] (localização: Seção 7, EX03)

# Pós-condições

* O relatório é gerado e exibido na tela, com opção de exportação.
* Nenhuma alteração é feita nos dados operacionais do sistema (exceto quando `FA02` salva um filtro favorito).[^uc19] (localização: Seção 4 e Seção 6, FA02)

# Rastreabilidade

* Realiza [RF-024](../requisitos/rf-024-painel-gerencial-relatorios-lava-jato.md).
* Aplica [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-010](../regras-de-negocio/rn-010-isolamento-transacional-cliente-lava-jato.md) (isolamento dos dados do lava-jato).
* Consulta as entidades [Agendamento](../entidades/agendamento.md), [Serviço](../entidades/servico.md), [Avaliação](../entidades/avaliacao.md), [Veículo](../entidades/veiculo.md) e [Lava-jato](../entidades/lava-jato.md).

[^uc19]: [Caso de Uso UC19 - Gerar Relatórios Operacionais](../fontes/uc19-gerar-relatorios-operacionais.md)
