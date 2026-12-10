---
type: Entidade
title: Customização de Serviço
description: Registro de preço e duração de um Serviço para uma categoria específica de veículo.
tags: [entidade, servico, customizacao, preco, duracao]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
---

# Descrição

Entidade que reifica o registro de preço e duração de um [Serviço](./servico.md) para cada [categoria de veículo](../glossario/categoria-de-veiculo.md) atendida. Inicialmente derivada do minimundo ("o preço e a duração do serviço são customizados por uma ou mais categorias de veículo")[^minimundo] (localização: parágrafo 5) e de [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) ("registro de preço/duração para determinada categoria"),[^regras-de-negocio] (localização: RN02) foi explicitamente confirmada no documento de segurança como a tabela `categoria_veiculo_servico`.[^seguranca] (localização: Seção 2 e Seção 3.B)

A ausência desse registro indica que o serviço não atende à respectiva categoria de veículo, bloqueando sua seleção no agendamento ([RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).[^requisitos] [^regras-de-negocio] (localização: tabela RF, linha RF09; RN02)

No banco PostgreSQL (`categoria_veiculo_servico`), a leitura (`SELECT`) é pública ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para consulta de preços e durações, enquanto `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)) são restritos ao lava-jato responsável ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, subseção 3 e tabela RESUMO; Seção 3.B) O uso de exclusão física frente a [RNF-005](../requisitos/rnf-005-soft-delete.md) está em aberto em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| categoria do veículo | [Categoria de veículo](../glossario/categoria-de-veiculo.md) contemplada (`moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`). | Sim | explicita |
| preço | Valor cobrado pelo serviço para essa categoria de veículo. | Sim | explicita |
| duração | Tempo estimado de execução do serviço para essa categoria de veículo. | Sim | explicita |

# Relacionamentos

* Um(a) Customização de Serviço pertence a [Serviço](./servico.md) (cardinalidade: 1..N para 1; combinação única de serviço e categoria do veículo).[^minimundo] (localização: parágrafo 5)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
