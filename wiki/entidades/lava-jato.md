---
type: Entidade
title: Lava-jato
description: Especialização de Usuário que representa o estabelecimento prestador de serviços com capacidade simultânea, endereço completo e expediente.
tags: [entidade, lava-jato, estabelecimento]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
---

# Descrição

Especialização de [Usuário](./usuario.md) que representa o estabelecimento prestador de serviços de lava-jato no sistema Washii.[^minimundo] (localização: parágrafos 2 e 3)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| CNPJ | Cadastro Nacional da Pessoa Jurídica, validado matematicamente e único no sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)). | Sim | explicita |
| razão social | Nome empresarial oficial registrado do estabelecimento. | Sim | explicita |
| nome fantasia | Nome comercial pelo qual o estabelecimento é conhecido. | Sim | explicita |
| capacidade de atendimento simultâneo | Limite máximo de atendimentos simultâneos suportados pelo estabelecimento ([RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)). | Sim | explicita |
| logradouro | Rua, avenida ou logradouro do endereço completo. | Sim | explicita |
| número | Número do imóvel no logradouro. | Sim | explicita |
| bairro | Bairro do endereço completo. | Sim | explicita |
| CEP | Código de Endereçamento Postal do estabelecimento. | Sim | explicita |
| latitude | Coordenada geográfica de latitude para localização e rotas ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)). | Sim | explicita |
| longitude | Coordenada geográfica de longitude para localização e rotas ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)). | Sim | explicita |

# Relacionamentos

* Um(a) Lava-jato é uma especialização de [Usuário](./usuario.md) (cardinalidade: 1 para 1).[^minimundo] (localização: parágrafo 2)
* Um(a) Lava-jato possui [Dia de Expediente](./dia-de-expediente.md) (cardinalidade: 1 para 1..N).[^minimundo] (localização: parágrafo 3)
* Um(a) Lava-jato oferece [Serviço](./servico.md) (cardinalidade: 1 para 1..N).[^minimundo] (localização: parágrafo 5)
* Um(a) Lava-jato atende [Agendamento](./agendamento.md) (cardinalidade: 1 para 0..N, derivada dos serviços contratados e da validação de capacidade em [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).[^minimundo] [^regras-de-negocio] (localização: minimundo parágrafo 6; RN01)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
