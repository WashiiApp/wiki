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
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Descrição

Entidade que reifica o registro de preço e duração de um [Serviço](./servico.md) para cada [categoria de veículo](../glossario/categoria-de-veiculo.md) atendida. Inicialmente derivada do minimundo ("o preço e a duração do serviço são customizados por uma ou mais categorias de veículo")[^minimundo] (localização: parágrafo 5) e de [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) ("registro de preço/duração para determinada categoria"),[^regras-de-negocio] (localização: RN02) foi explicitamente confirmada no documento de segurança como a tabela `categoria_veiculo_servico`.[^seguranca] (localização: Seção 2 e Seção 3.B)

A ausência desse registro indica que o serviço não atende à respectiva categoria de veículo, bloqueando sua seleção no agendamento ([RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md), [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md)).[^requisitos] [^regras-de-negocio] (localização: tabela RF, linha RF09; RN02)

No banco PostgreSQL (`categoria_veiculo_servico`), a leitura (`SELECT`) é pública ([RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para consulta de preços e durações, enquanto `INSERT`, `UPDATE` e `DELETE` ([Hard delete](../glossario/hard-delete.md)) são restritos ao lava-jato responsável ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, subseção 3 e tabela RESUMO; Seção 3.B) Nos diagramas MER, `categoria_veiculo_servico` é modelada como entidade associativa no conceitual e tabela com chave substituta `id (PK INT)` no lógico, tipando `preco` como `FLOAT` e `duracao` como `TIME` ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) O uso de exclusão física frente a [RNF-005](../requisitos/rnf-005-soft-delete.md) está em aberto em [PEN-010](../pendencias/pen-010-contradicao-hard-delete-vs-rnf05-soft-delete.md).

Nos contratos REST (`LavaJatoController`), os preços e durações por categoria são gerenciados em `/lavajatos/{lavaJatoId}/servicos/{servicoId}/precos` (`GET`, `POST`, `PUT`, `DELETE`), utilizando `UUID` para `id` e `categoriaVeiculoId`, valor decimal em `preco` e formato `"HH:mm:ss"` (`TIME`) em `duracao`.[^contrato-lava-jato-controller] (localização: seção Preços por categoria) A separação entre `POST .../servicos` e `POST .../precos` diverge da criação conjunta exigida em [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md) ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador único da customização (`PK INT` no modelo lógico).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico) | Sim | explicita |
| categoria do veículo | Referência à [Categoria de Veículo](./categoria-veiculo.md) (`id_categoria_veiculo FK INT`; `moto`, `carro`, `pickup`, `caminhão`, `van`, `SUV`).[^diagrama-mer] | Sim | explicita |
| preço | Valor cobrado pelo serviço para essa categoria de veículo (`preco FLOAT` no modelo lógico; ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)). | Sim | explicita |
| duração | Tempo estimado de execução do serviço para essa categoria de veículo (`duracao TIME` no modelo lógico; ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Customização de Serviço associa [Serviço](./servico.md) (`id_servico`) e [Categoria de Veículo](./categoria-veiculo.md) (`id_categoria_veiculo`) (cardinalidade: `0..N` para `1` em cada ponta no modelo lógico; `0..N` em `servico` e `1..N` em `categoria_veiculo` no conceitual — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
